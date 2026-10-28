from pathlib import Path
import sys,json,sqlite3,hashlib,random,time
import torch
from torch_geometric.loader import DataLoader
BASE=Path(__file__).resolve().parent
RUN=BASE.parent/'graphsage_residual'
sys.path.insert(0,str(RUN))
from train_residual import Encoder,DATA,Patients,evaluate
from residual_model import KGGraphSAGE
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def signature(r):return json.dumps([r['age'],r['sex'],sorted(r['tokens'])],separators=(',',':'))
def main():
    torch.set_num_threads(4);torch.manual_seed(20261025)
    result={'date':'2026-10-25','test_opened':False,'new_training':False,'sample_seed':20261025}
    identity=read(RUN/'outputs/identity.json')
    files={'model_code_sha256':Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks/graphsage_pilot/train_pilot.py','residual_code_sha256':RUN/'residual_model.py','training_code_sha256':RUN/'train_residual.py'}
    result['identity_checks']={k:sha(p)==identity[k] for k,p in files.items()}
    result['identity_checks']['database']=sha(DATA/'patients.sqlite')==identity['prepared_data']['database_sha256']
    result['identity_checks'].update({n:sha(DATA/n)==v for n,v in identity['prepared_data']['metadata_sha256'].items()})
    assert all(result['identity_checks'].values())
    result['checkpoint_sha256']=sha(RUN/'outputs/best_model.pt')
    print('Identity verified; scanning prepared train/validate inputs.',flush=True)
    with sqlite3.connect(f'file:{(DATA/"patients.sqlite").as_posix()}?mode=ro',uri=True) as c:
        result['counts']=dict(c.execute('SELECT split,count(*) FROM patients GROUP BY split'))
        vs=set();val_dupes=0
        for (s,) in c.execute("SELECT record FROM patients WHERE split='validate'"):
            sig=signature(json.loads(s));val_dupes+=sig in vs;vs.add(sig)
        overlap=0
        for (s,) in c.execute("SELECT record FROM patients WHERE split='train'"):
            overlap+=signature(json.loads(s)) in vs
    result['input_overlap']={'train_records_matching_validation':overlap,'validation_unique_inputs':len(vs),'validation_duplicate_excess':val_dupes,'definition':'age, sex, sorted tokens; target excluded'}
    assert overlap==0
    enc=Encoder(DATA);train=Patients(DATA/'patients.sqlite','train',enc);val=Patients(DATA/'patients.sqlite','validate',enc)
    ck=torch.load(RUN/'outputs/best_model.pt',map_location='cpu',weights_only=True)
    device='cuda' if torch.cuda.is_available() else 'cpu'
    model=KGGraphSAGE(enc,train[0].edge_types).to(device);model.load_state_dict(ck['model_state']);model.eval()
    result['epoch']=ck['epoch'];result['device']=device
    # Mutate the label on a labeled graph: forward must not use it.
    # CPU avoids CUDA scatter reduction roundoff in exact invariance checks.
    model=model.cpu();g=train[0];changed=g.clone();changed['patient'].y=(changed['patient'].y+1)%49
    with torch.inference_mode():
        result['label_mutation_max_logit_difference']=float((model(g)-model(changed)).abs().max())
        unlabeled=g.clone();del unlabeled['patient'].y
        result['label_removal_max_logit_difference']=float((model(g)-model(unlabeled)).abs().max())
    assert result['label_mutation_max_logit_difference']==0 and result['label_removal_max_logit_difference']==0
    model=model.to(device)
    result['samples']={}
    for name,ds in [('train',train),('validate',val)]:
        indices=sorted(random.Random(20261025).sample(range(len(ds)),10000))
        (BASE/f'{name}_sample_indices.json').write_text(json.dumps(indices),encoding='utf-8')
        t=time.time();print(f'Evaluating {name}: 10000 uniformly sampled records, frozen epoch 4, dropout off.',flush=True)
        metrics,cm=evaluate(model,torch.utils.data.Subset(ds,indices),device,16)
        result['samples'][name]={'metrics':metrics,'confusion_matrix':cm.tolist(),'seconds':time.time()-t}
        print(json.dumps({'split':name,**metrics}),flush=True)
    result['classes']=enc.classes;result['history']=read(RUN/'outputs/results.json')['history']
    full=read(RUN/'outputs/best_validation.json');cm=torch.tensor(full['confusion_matrix']);rows=[]
    for i,name in enumerate(enc.classes):
        tp=int(cm[i,i]);n=int(cm[i].sum());pred=int(cm[:,i].sum())
        rows.append({'class':name,'n':n,'errors':n-tp,'recall':tp/n,'precision':tp/pred if pred else 0,'f1':2*tp/(n+pred) if n+pred else 0})
    result['full_validation_per_class']=sorted(rows,key=lambda r:r['recall'])
    (BASE/'audit_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    lines=['| Hastalık | Kayıt | Hata | Precision | Recall | F1 |','|---|---:|---:|---:|---:|---:|']
    for r in result['full_validation_per_class']:lines.append(f"| {r['class']} | {r['n']} | {r['errors']} | {r['precision']:.4f} | {r['recall']:.4f} | {r['f1']:.4f} |")
    (BASE/'SINIF_METRIKLERI.md').write_text('\n'.join(lines),encoding='utf-8')
    print('Audit complete: '+str(BASE/'audit_results.json'),flush=True)
if __name__=='__main__':main()
