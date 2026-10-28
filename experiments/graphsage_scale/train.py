from pathlib import Path
import sys,json,sqlite3,time,random,hashlib,threading
import psutil
import torch
import torch.nn.functional as F
from torch_geometric.loader import DataLoader
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent/'graphsage_pilot'))
from train_pilot import Encoder,KGGraphSAGE,read,save,evaluate

class Patients(torch.utils.data.Dataset):
    def __init__(self,path,split,encoder):
        self.path=path;self.split=split;self.encoder=encoder;self.conn=None
        with sqlite3.connect(path) as c:
            sql="SELECT idx FROM patients t WHERE t.split=?"
            if split=='train':sql+=" AND NOT EXISTS(SELECT 1 FROM patients v WHERE v.split='validate' AND v.signature=t.signature)"
            self.indices=[r[0] for r in c.execute(sql+' ORDER BY idx',(split,))]
        self.n=len(self.indices)
    def __len__(self):return self.n
    def record(self,i):
        if self.conn is None:self.conn=sqlite3.connect(f'file:{self.path.as_posix()}?mode=ro',uri=True)
        row=self.conn.execute('SELECT record FROM patients WHERE split=? AND idx=?',(self.split,self.indices[int(i)])).fetchone()
        return json.loads(row[0])
    def __getitem__(self,i):return self.encoder.labeled(self.record(i))

def main():
    out=BASE/'outputs';out.mkdir(exist_ok=True)
    if (out/'results.json').exists():raise RuntimeError('Completed run exists; preserve it.')
    torch.set_num_threads(4);random.seed(42);torch.manual_seed(42);torch.cuda.manual_seed_all(42)
    assert torch.cuda.is_available()
    enc=Encoder(BASE/'data');train=Patients(BASE/'data/patients.sqlite','train',enc);val=Patients(BASE/'data/patients.sqlite','validate',enc)
    cfg={'seed':42,'train_n':len(train),'validation_n':len(val),'batch_size':16,'hidden':64,'layers':3,'dropout':.1,'lr':.001,'weight_decay':.0001,'max_epochs':5,'early_stopping_patience':2,'selection':'minimum validation cross entropy','test_used':False,'initialization':'fresh random; no pilot checkpoint','sampling':'uniform; approximately natural prevalence','loader':'SQLite records; graph built in __getitem__; num_workers=0'}
    save(out/'config.json',cfg)
    save(out/'overlap_policy.json',{'excluded_training_records':50000-len(train),'rule':'exclude training inputs matching selected validation age/sex/sorted tokens; retain original validation','source_splits_modified':False})
    model=KGGraphSAGE(enc,train[0].edge_types).cuda()
    tl=DataLoader(train,batch_size=16,shuffle=True,num_workers=0,generator=torch.Generator().manual_seed(42));vl=DataLoader(val,batch_size=16,shuffle=False,num_workers=0)
    # Validate lazy loading and batch construction before long run.
    batch=next(iter(vl)).cuda();model.eval()
    with torch.no_grad():assert model(batch).shape==(16,49)
    opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.0001)
    peak=[0];stop=threading.Event()
    def monitor():
        process=psutil.Process()
        while not stop.is_set():peak[0]=max(peak[0],process.memory_info().rss);stop.wait(.2)
    watcher=threading.Thread(target=monitor,daemon=True);watcher.start()
    torch.cuda.reset_peak_memory_stats();start=time.perf_counter();best=float('inf');bad=0;history=[]
    for epoch in range(1,6):
        begin=time.perf_counter();model.train();loss_sum=n=0;loading=compute=0.;last=time.perf_counter()
        for step,batch in enumerate(tl,1):
            loading+=time.perf_counter()-last
            t=time.perf_counter();batch=batch.cuda();opt.zero_grad(set_to_none=True);scores=model(batch)
            loss=F.cross_entropy(scores,batch['patient'].y);assert torch.isfinite(loss)
            loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5);opt.step()
            loss_sum+=loss.item()*batch['patient'].y.numel();n+=batch['patient'].y.numel()
            compute+=time.perf_counter()-t;last=time.perf_counter()
            if step%1000==0:print(json.dumps({'epoch':epoch,'records':n,'elapsed':round(time.perf_counter()-begin,1)}),flush=True)
        metrics,_=evaluate(model,vl,'cuda')
        row={'epoch':epoch,'train_loss':loss_sum/n,'seconds':time.perf_counter()-begin,'loader_seconds':loading,'train_compute_seconds':compute,**{'validation_'+k:v for k,v in metrics.items()}}
        history.append(row);save(out/'history.json',history);print(json.dumps(row),flush=True)
        if metrics['loss']<best:
            best=metrics['loss'];best_epoch=epoch;bad=0
            torch.save({'model_state':model.state_dict(),'config':cfg,'classes':enc.classes,'evidence_codes':enc.codes,'value_tokens':enc.tokens,'epoch':epoch},out/'best_model.pt')
        else:bad+=1
        if bad>=2:break
    model.load_state_dict(torch.load(out/'best_model.pt',map_location='cuda',weights_only=True)['model_state'])
    metrics,scores=evaluate(model,vl,'cuda');cm=torch.zeros(49,49,dtype=torch.long)
    with (out/'validation_predictions.jsonl').open('w',encoding='utf-8') as f:
        for i,s in enumerate(scores):
            r=val.record(i);ranking=sorted(range(49),key=lambda j:s[j],reverse=True);cm[enc.classes.index(r['target']),ranking[0]]+=1
            f.write(json.dumps({'id':r['id'],'target':r['target'],'top5':[enc.classes[j] for j in ranking[:5]],'scores':s})+'\n')
    stop.set();watcher.join()
    save(out/'confusion_matrix.json',{'classes':enc.classes,'rows_true_columns_predicted':cm.tolist()})
    results={'config':cfg,'best_epoch':best_epoch,'best_validation':metrics,'history':history,'seconds':time.perf_counter()-start,'peak_sampled_process_ram_mib':peak[0]/2**20,'peak_torch_allocated_vram_mib':torch.cuda.max_memory_allocated()/2**20,'peak_torch_reserved_vram_mib':torch.cuda.max_memory_reserved()/2**20,'gpu':torch.cuda.get_device_name(),'torch':torch.__version__,'note':'Development validation, not test. Different sampling from pilot: not a controlled performance comparison.'}
    save(out/'results.json',results)
    files=[BASE/'train.py',BASE/'prepare.py',BASE.parent/'graphsage_pilot/train_pilot.py',*list((BASE/'data').iterdir())]
    save(out/'sha256.json',{str(p.relative_to(BASE.parent)):hashlib.file_digest(p.open('rb'),'sha256').hexdigest() for p in files if p.is_file()})
    print(json.dumps({'completed':True,**results}),flush=True)
if __name__=='__main__':main()
