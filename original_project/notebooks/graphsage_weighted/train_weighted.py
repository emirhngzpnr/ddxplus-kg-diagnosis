"""Separate weighted-loss GraphSAGE experiment. Uses existing full train/validate; no test."""
from pathlib import Path
import sys,json,sqlite3,time,argparse,hashlib
import torch
import torch.nn.functional as F
from torch_geometric.loader import DataLoader
from filelock import FileLock,Timeout
BASE=Path(__file__).resolve().parent
DATA=BASE.parent/"graphsage_full/data"
sys.path.insert(0,str(BASE.parent/"graphsage_full"))
sys.path.insert(0,str(BASE.parent/'graphsage_pilot'))
from train_pilot import Encoder,KGGraphSAGE
from prepare_full import prepare,read,save,sha
from weighting import sample_weights, WEIGHTS

class Patients(torch.utils.data.Dataset):
    def __init__(self,db,split,enc,limit=None):
        assert split in ('train','validate')
        self.db=db;self.split=split;self.enc=enc;self.conn=None
        with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as c:self.n=c.execute('SELECT COUNT(*) FROM patients WHERE split=?',(split,)).fetchone()[0]
        if limit:self.n=min(self.n,limit)
    def __len__(self):return self.n
    def __getitem__(self,i):
        if self.conn is None:self.conn=sqlite3.connect(f'file:{self.db.as_posix()}?mode=ro',uri=True)
        r=json.loads(self.conn.execute('SELECT record FROM patients WHERE split=? AND idx=?',(self.split,int(i))).fetchone()[0])
        return self.enc.labeled(r)

def atomic_checkpoint(path,state):
    tmp=path.with_suffix('.tmp');torch.save(state,tmp);tmp.replace(path)

@torch.no_grad()
def evaluate(model,data,device,batch_size):
    model.eval();cm=torch.zeros(49,49,dtype=torch.long);total=0;loss=0.;hits=[0,0,0]
    loader=DataLoader(data,batch_size=batch_size,shuffle=False,num_workers=0,generator=torch.Generator().manual_seed(333))
    for batch in loader:
        batch=batch.to(device);s=model(batch);y=batch['patient'].y
        loss+=float(F.cross_entropy(s,y,reduction='sum'));total+=len(y);rank=s.topk(5,dim=1).indices
        for j,k in enumerate([1,3,5]):hits[j]+=int((rank[:,:k]==y[:,None]).any(1).sum())
        cm+=torch.bincount((y*49+rank[:,0]).cpu(),minlength=49*49).reshape(49,49)
    return {'loss':loss/total,'top1':hits[0]/total,'top3':hits[1]/total,'top5':hits[2]/total,'macro_f1':float((2*cm.diag()/(cm.sum(0)+cm.sum(1)).clamp(min=1)).mean()),'n':total},cm

def run(data_dir,out,device='cuda',limit=None,max_epochs=5,save_every=500,stop_after_batches=None):
    out.mkdir(parents=True,exist_ok=True)
    torch.set_num_threads(4);torch.manual_seed(42)
    if device=='cuda':torch.cuda.manual_seed_all(42)
    enc=Encoder(data_dir);train=Patients(data_dir/'patients.sqlite','train',enc,limit);val=Patients(data_dir/'patients.sqlite','validate',enc,limit)
    config={'seed':42,'train_n':len(train),'validation_n':len(val),'batch_size':16,'hidden':64,'layers':3,'dropout':.1,'lr':.001,'weight_decay':.0001,'max_epochs':max_epochs,'patience':2,'checkpoint_every_batches':save_every,'test_used':False,'initialization':'fresh random, or resume same full run','selection':'minimum validation cross entropy','device':device}
    config['loss']='mean(sample_weight * cross_entropy); class-normalized acute subgroup weighting'
    config['loss_weights']=WEIGHTS
    identity={'config':config,'model_code_sha256':sha(BASE.parent/'graphsage_pilot/train_pilot.py'),'training_code_sha256':sha(Path(__file__)),'weighting_code_sha256':sha(BASE/'weighting.py'),'prepared_data':read(data_dir/'ready.json')}
    if (out/'identity.json').exists():assert read(out/'identity.json')==identity,'Run identity changed. Use a new run folder; do not overwrite checkpoints.'
    else:save(out/'identity.json',identity)
    if (out/'results.json').exists():print('This run is already complete. Read outputs/results.json; no retraining started.',flush=True);return
    model=KGGraphSAGE(enc,train[0].edge_types).to(device);opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.0001)
    state={'epoch':1,'cursor':0,'best_loss':float('inf'),'best_epoch':None,'bad_epochs':0,'history':[],'loss_sum':0.,'seen':0,'elapsed_seconds':0.}
    last=out/'last_checkpoint.pt'
    if last.exists():
        ck=torch.load(last,map_location='cpu',weights_only=True);model.load_state_dict(ck['model']);opt.load_state_dict(ck['optimizer']);state=ck['state']
        torch.set_rng_state(ck['rng_cpu'])
        if device=='cuda':torch.cuda.set_rng_state_all(ck['rng_cuda'])
        print(f"Resuming epoch {state['epoch']} after {state['cursor']:,} training records.",flush=True)
    start=time.perf_counter();elapsed_before=state['elapsed_seconds'];batches_this_call=0
    def checkpoint():
        state['elapsed_seconds']=elapsed_before+time.perf_counter()-start
        atomic_checkpoint(last,{'model':model.state_dict(),'optimizer':opt.state_dict(),'state':state,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state_all() if device=='cuda' else []})
    while state['epoch']<=max_epochs and state['bad_epochs']<2:
        epoch=state['epoch'];order=torch.randperm(len(train),generator=torch.Generator().manual_seed(42+epoch)).tolist()
        remaining=order[state['cursor']:]
        loader=DataLoader(train,batch_size=16,sampler=remaining,num_workers=0,generator=torch.Generator().manual_seed(777+epoch))
        model.train()
        for batch in loader:
            batch=batch.to(device);opt.zero_grad(set_to_none=True);s=model(batch);loss=(F.cross_entropy(s,batch['patient'].y,reduction='none')*sample_weights(batch,enc)).mean()
            assert torch.isfinite(loss),'Non-finite loss; last checkpoint preserved.'
            loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5);opt.step()
            n=len(batch['patient'].y);state['cursor']+=n;state['seen']+=n;state['loss_sum']+=float(loss.detach())*n;batches_this_call+=1
            if batches_this_call%save_every==0 or state['cursor']==len(train):
                checkpoint();progress={'phase':'training','epoch':epoch,'processed':state['cursor'],'train_n':len(train),'elapsed_seconds':state['elapsed_seconds'],'test_used':False}
                save(out/'progress.json',progress);print(json.dumps(progress),flush=True)
            if stop_after_batches and batches_this_call>=stop_after_batches:checkpoint();return
        save(out/'progress.json',{'phase':'validation','epoch':epoch,'validation_n':len(val),'test_used':False});print(f'Epoch {epoch}: validating {len(val):,} records...',flush=True)
        metrics,cm=evaluate(model,val,device,16)
        row={'epoch':epoch,'train_loss':state['loss_sum']/state['seen'],**{'validation_'+k:v for k,v in metrics.items()}}
        state['history'].append(row);save(out/'history.json',state['history']);print(json.dumps(row),flush=True)
        if metrics['loss']<state['best_loss']:
            state['best_loss']=metrics['loss'];state['best_epoch']=epoch;state['bad_epochs']=0
            atomic_checkpoint(out/'best_model.pt',{'model_state':model.state_dict(),'config':config,'classes':enc.classes,'evidence_codes':enc.codes,'value_tokens':enc.tokens,'epoch':epoch})
            save(out/'best_validation.json',{'metrics':metrics,'classes':enc.classes,'confusion_matrix':cm.tolist()})
        else:state['bad_epochs']+=1
        state.update(epoch=epoch+1,cursor=0,loss_sum=0.,seen=0);checkpoint()
    results={'config':config,'best_epoch':state['best_epoch'],'best_validation':read(out/'best_validation.json')['metrics'],'history':state['history'],'elapsed_seconds':state['elapsed_seconds'],'test_used':False,'note':'Development validation; no final test evaluation. Validation has previously guided model development.'}
    save(out/'results.json',results);save(out/'progress.json',{'phase':'completed','best_epoch':state['best_epoch'],'test_used':False});print('Training complete. Best model: '+str(out/'best_model.pt'),flush=True)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--prepare-only',action='store_true');args=parser.parse_args()
    out=BASE/'outputs';out.mkdir(exist_ok=True)
    with FileLock(str(out/'run.lock'),timeout=0):
        prepare()
        if args.prepare_only:return
        assert torch.cuda.is_available(),'CUDA unavailable: select the project .venv; CPU full training was not started.'
        print('GPU: '+torch.cuda.get_device_name(),flush=True)
        ready=read(DATA/'ready.json')
        assert sha(DATA/'patients.sqlite')==ready['database_sha256'],'Prepared database changed.'
        for name,digest in ready['metadata_sha256'].items():assert sha(DATA/name)==digest,'Metadata changed.'
        assert ready['counts']=={'train':1020077,'validate':132448}
        run(DATA,out)
if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:print('\nStopped. Rerun the same command to resume from the last saved checkpoint.',flush=True)
    except Timeout:raise SystemExit('Another process is using this run. Do not start a second training process.')
