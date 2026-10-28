"""Controlled fresh GraphSAGE sampling pilot, using original TRAIN only.

Internal holdout is grouped by exact input; no official validation or test reads.
"""
from pathlib import Path
import sys,json,sqlite3,hashlib,heapq,argparse,random
import torch
import torch.nn.functional as F
from torch_geometric.loader import DataLoader
from filelock import FileLock
BASE=Path(__file__).resolve().parent
ROOT=Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks'
sys.path.insert(0,str(ROOT/'graphsage_pilot'))
from train_pilot import Encoder,KGGraphSAGE
sys.path.insert(0,str(ROOT/'graphsage_full'))
from train_full import evaluate,atomic_checkpoint
A='Acute rhinosinusitis';C='Chronic rhinosinusitis'
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sig(r):return hashlib.sha256(json.dumps([r['age'],r['sex'],sorted(r['tokens'])],ensure_ascii=False).encode()).hexdigest()
def prepare():
 data=BASE/'data';data.mkdir(exist_ok=True)
 if (data/'manifest.json').exists():return
 rows={'fit':[],'holdout':[]};heaps={}
 db=ROOT/'graphsage_full/data/patients.sqlite'
 with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as con:
  for (raw,) in con.execute("SELECT record FROM patients WHERE split='train' ORDER BY idx"):
   r=json.loads(raw);h=sig(r);part='holdout' if int(h[:8],16)%5==0 else 'fit'
   if r['target'] in (A,C):rows[part].append(r);continue
   heap=heaps.setdefault((part,r['target']),[]);cap=256 if part=='fit' else 64
   item=(-int(h,16),r['id'],r)
   if len(heap)<cap:heapq.heappush(heap,item)
   elif item[:2]>heap[0][:2]:heapq.heapreplace(heap,item)
 for (part,_),heap in heaps.items():rows[part].extend(item[2] for item in heap)
 for v in rows.values():v.sort(key=lambda r:r['id'])
 assert not {sig(r) for r in rows['fit']}&{sig(r) for r in rows['holdout']}
 tokens={d:{t for r in rows['fit'] if r['target']==d for t in r['tokens']} for d in (A,C)}
 unique=tokens[A]^tokens[C]
 counts={d:sum(r['target']==d and not unique.intersection(r['tokens']) for r in rows['fit']) for d in (A,C)}
 multiplier=min(6.,max(1.,counts[C]/max(counts[A],1)))
 for part in rows:save(data/(part+'.json'),rows[part])
 save(data/'manifest.json',{'source':'prepared train split only','fit_n':len(rows['fit']),'holdout_n':len(rows['holdout']),'exact_input_overlap':0,'shared_support_fit_counts':counts,'unique_tokens_from_fit_only':sorted(unique),'acute_shared_sampling_multiplier':multiplier,'other_class_caps':{'fit':256,'holdout':64},'official_validation_used':False,'test_used':False,'note':'Pair-focused pilot with all 49 labels; class proportions differ from full data. Not a final diagnosis model.'})
 print(json.dumps(read(data/'manifest.json'),ensure_ascii=False),flush=True)
class Data(torch.utils.data.Dataset):
 def __init__(self,rows,enc):self.rows=rows;self.enc=enc
 def __len__(self):return len(self.rows)
 def __getitem__(self,i):return self.enc.labeled(self.rows[i])
def run(smoke=False):
 prepare();torch.set_num_threads(4);data=BASE/'data';manifest=read(data/'manifest.json')
 fit=read(data/'fit.json');hold=read(data/'holdout.json')
 if smoke:fit=fit[:64];hold=hold[:64]
 enc=Encoder(ROOT/'graphsage_full/data');ds=Data(fit,enc);val=Data(hold,enc)
 device='cpu' if smoke else 'cuda';assert smoke or torch.cuda.is_available(),'CUDA not available'
 unique=set(manifest['unique_tokens_from_fit_only']);weights=torch.tensor([manifest['acute_shared_sampling_multiplier'] if r['target']==A and not unique.intersection(r['tokens']) else 1. for r in fit],dtype=torch.double)
 results={};out=BASE/('smoke_outputs' if smoke else 'outputs');out.mkdir(exist_ok=True)
 for mode in ['uniform','balanced']:
  folder=out/mode;folder.mkdir(exist_ok=True)
  identity={'script':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'model_code':hashlib.sha256((ROOT/'graphsage_pilot/train_pilot.py').read_bytes()).hexdigest(),'fit':hashlib.sha256((data/'fit.json').read_bytes()).hexdigest(),'holdout':hashlib.sha256((data/'holdout.json').read_bytes()).hexdigest(),'manifest':manifest,'mode':mode,'smoke':smoke,'epochs':1 if smoke else 3,'batch_size':16}
  if (folder/'identity.json').exists():assert read(folder/'identity.json')==identity,'Run changed; use a new output folder.'
  else:save(folder/'identity.json',identity)
  if (folder/'results.json').exists():results[mode]=read(folder/'results.json');continue
  random.seed(42);torch.manual_seed(42)
  if device=='cuda':torch.cuda.manual_seed_all(42)
  model=KGGraphSAGE(enc,ds[0].edge_types).to(device);opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.0001)
  start=1;best=float('inf');history=[]
  if (folder/'last.pt').exists():
   ck=torch.load(folder/'last.pt',map_location=device,weights_only=True);model.load_state_dict(ck['model']);opt.load_state_dict(ck['optimizer']);start=ck['epoch']+1;best=ck['best'];history=ck['history'];torch.set_rng_state(ck['rng_cpu'].cpu())
   if device=='cuda':torch.cuda.set_rng_state_all([v.cpu() for v in ck['rng_cuda']])
  for epoch in range(start,identity['epochs']+1):
   gen=torch.Generator().manual_seed(42+epoch)
   # Both conditions sample with replacement; only probabilities differ.
   order=torch.multinomial(weights if mode=='balanced' else torch.ones_like(weights),len(fit),replacement=True,generator=gen).tolist()
   model.train();total=0.
   for b,g in enumerate(DataLoader(ds,batch_size=16,sampler=order,generator=torch.Generator().manual_seed(777+epoch))):
    g=g.to(device);opt.zero_grad(set_to_none=True);s=model(g);loss=F.cross_entropy(s,g['patient'].y);assert torch.isfinite(loss);loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5);opt.step();total+=float(loss.detach())*len(g['patient'].y)
    if b%1000==0:print(f'{mode} epoch {epoch}: {b*16}/{len(fit)}',flush=True)
   metrics,cm=evaluate(model,val,device,16);row={'epoch':epoch,'train_loss':total/len(fit),'metrics':metrics};history.append(row)
   if metrics['loss']<best:
    best=metrics['loss'];atomic_checkpoint(folder/'best_model.pt',{'model_state':model.state_dict(),'epoch':epoch,'classes':enc.classes})
    save(folder/'best_validation.json',{'epoch':epoch,'metrics':metrics,'classes':enc.classes,'confusion_matrix':cm.tolist()})
   atomic_checkpoint(folder/'last.pt',{'model':model.state_dict(),'optimizer':opt.state_dict(),'epoch':epoch,'best':best,'history':history,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state_all() if device=='cuda' else []})
   print(json.dumps({'mode':mode,**row}),flush=True)
  result=read(folder/'best_validation.json');result['history']=history;save(folder/'results.json',result);results[mode]=result
 comparison={}
 for mode,r in results.items():
  z={'metrics':r['metrics'],'epoch':r['epoch']}
  for d in (A,C):
   i=enc.classes.index(d);cm=r['confusion_matrix'];n=sum(cm[i]);tp=cm[i][i];pred=sum(v[i] for v in cm)
   z[d]={'n':n,'correct':tp,'recall':tp/n if n else None,'precision':tp/pred if pred else 0}
  comparison[mode]=z
 save(out/'comparison.json',comparison);print(json.dumps(comparison,ensure_ascii=False,indent=2))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--prepare-only',action='store_true');parser.add_argument('--smoke',action='store_true');args=parser.parse_args()
 with FileLock(str(BASE/'run.lock'),timeout=0):
  if args.prepare_only:prepare()
  else:run(args.smoke)
