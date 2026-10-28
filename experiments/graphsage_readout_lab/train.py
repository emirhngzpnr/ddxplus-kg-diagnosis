"""Sequential, resumable, train-only GraphSAGE readout experiments."""
from common import *
from models import ReadoutGraphSAGE,VARIANTS
import argparse,time,random
import torch
import torch.nn.functional as F
from torch_geometric.loader import DataLoader
from filelock import FileLock
sys.path.insert(0,str(ROOT/'graphsage_full'))
from train_full import atomic_checkpoint
class Data(torch.utils.data.Dataset):
 def __init__(self,rows,enc):self.rows=rows;self.enc=enc
 def __len__(self):return len(self.rows)
 def __getitem__(self,i):return self.enc.labeled(self.rows[i])
@torch.no_grad()
def evaluate(model,ds,device,unique):
 model.eval();cm=torch.zeros(49,49,dtype=torch.long);loss=0.;hits=[0,0,0];predictions=[];count=0
 for g in DataLoader(ds,batch_size=16,shuffle=False,generator=torch.Generator().manual_seed(333)):
  g=g.to(device);s=model(g);y=g['patient'].y;loss+=float(F.cross_entropy(s,y,reduction='sum'));rank=s.topk(5,dim=1).indices
  for j,k in enumerate([1,3,5]):hits[j]+=int((rank[:,:k]==y[:,None]).any(1).sum())
  cm+=torch.bincount((y*49+rank[:,0]).cpu(),minlength=49*49).reshape(49,49);predictions.extend(rank[:,0].cpu().tolist());count+=len(y)
 per={}
 for d in [A,C]:
  i=ds.enc.classes.index(d);n=int(cm[i].sum());tp=int(cm[i,i]);pr=int(cm[:,i].sum())
  per[d]={'n':n,'correct':tp,'recall':tp/n if n else 0,'precision':tp/pr if pr else 0,'f1':2*tp/(n+pr) if n+pr else 0}
  sub=[j for j,r in enumerate(ds.rows) if r['target']==d and not unique.intersection(r['tokens'])]
  per[d]['shared_support']={'n':len(sub),'correct':sum(predictions[j]==i for j in sub)}
 return {'loss':loss/count,'top1':hits[0]/count,'top3':hits[1]/count,'top5':hits[2]/count,'macro_f1':float((2*cm.diag()/(cm.sum(0)+cm.sum(1)).clamp(min=1)).mean()),'n':count,'pair':per,'pair_mean_f1':sum(z['f1'] for z in per.values())/2,'classes':ds.enc.classes,'confusion_matrix':cm.tolist()}
def compare(root):
 rows={v:read(root/v/'results.json') for v in VARIANTS if (root/v/'results.json').exists()}
 if 'baseline' not in rows:return
 b=rows['baseline']['best'];out={}
 for v,r in rows.items():
  m=r['best'];gates={'acute_recall_gain_2pp':m['pair'][A]['recall']>=b['pair'][A]['recall']+.02,'chronic_recall_drop_at_most_0_2pp':m['pair'][C]['recall']>=b['pair'][C]['recall']-.002,'acute_precision_drop_at_most_0_2pp':m['pair'][A]['precision']>=b['pair'][A]['precision']-.002,'pair_mean_f1_improves':m['pair_mean_f1']>b['pair_mean_f1'],'macro_f1_drop_at_most_0_001':m['macro_f1']>=b['macro_f1']-.001,'top3_not_lower':m['top3']>=b['top3']}
  out[v]={'best_epoch':r['best_epoch'],'parameters':r['parameters'],'metrics':{k:m[k] for k in ['loss','top1','top3','macro_f1','pair','pair_mean_f1']},'pilot_gates':gates,'pilot_gates_passed':all(gates.values())}
 save(root/'comparison.json',out)
def run(variant,seed,smoke=False):
 torch.set_num_threads(4);random.seed(seed);torch.manual_seed(seed)
 device='cpu' if smoke else 'cuda';assert smoke or torch.cuda.is_available(),'CUDA unavailable; full pilot not started.'
 if device=='cuda':torch.cuda.manual_seed_all(seed)
 manifest=read(BASE/'data/manifest.json')
 for part in ['fit','dev']:assert sha(BASE/'data'/(part+'.json'))==manifest['hashes'][part]
 rows=read(BASE/'data/fit.json');val=read(BASE/'data/dev.json')
 if smoke:rows=rows[:32];val=val[:32]
 enc=Encoder(ROOT/'graphsage_full/data');ds=Data(rows,enc);vd=Data(val,enc);unique=set(manifest['fit_unique_pair_tokens'])
 root=BASE/('smoke_outputs' if smoke else 'outputs')/f'seed_{seed}';out=root/variant;out.mkdir(parents=True,exist_ok=True)
 config={'variant':variant,'seed':seed,'epochs':1 if smoke else 5,'patience':2,'batch_size':16,'hidden':64,'layers':3,'dropout':.1,'lr':.001,'weight_decay':.0001,'fit_n':len(ds),'dev_n':len(vd),'loss':'unweighted cross entropy','sampling':'uniform shuffle without replacement','selection':'minimum dev cross entropy','device':device}
 identity={'config':config,'data':manifest['hashes'],'code':{p.name:sha(p) for p in [BASE/'train.py',BASE/'models.py',BASE/'common.py',ROOT/'graphsage_pilot/train_pilot.py',ROOT/'graphsage_full/train_full.py']},'metadata':{n:sha(ROOT/'graphsage_full/data'/n) for n in ['release_evidences.json','release_conditions.json','classes.json']}}
 if (out/'identity.json').exists():assert read(out/'identity.json')==identity,'Inputs/code changed. Existing run preserved; use a new run folder.'
 else:save(out/'identity.json',identity)
 if (out/'results.json').exists():print(variant+': already completed',flush=True);compare(root);return
 model=ReadoutGraphSAGE(enc,ds[0].edge_types,variant).to(device);opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.0001)
 state={'epoch':1,'cursor':0,'best_loss':float('inf'),'best_epoch':None,'bad_epochs':0,'loss_sum':0.,'seen':0,'history':[],'seconds':0.}
 if (out/'last.pt').exists():
  ck=torch.load(out/'last.pt',map_location='cpu',weights_only=True);model.load_state_dict(ck['model']);opt.load_state_dict(ck['optimizer']);state=ck['state'];torch.set_rng_state(ck['rng_cpu'])
  if device=='cuda':torch.cuda.set_rng_state_all(ck['rng_cuda'])
 before=state['seconds'];start=time.perf_counter()
 def checkpoint():
  state['seconds']=before+time.perf_counter()-start
  atomic_checkpoint(out/'last.pt',{'model':model.state_dict(),'optimizer':opt.state_dict(),'state':state,'rng_cpu':torch.get_rng_state(),'rng_cuda':torch.cuda.get_rng_state_all() if device=='cuda' else []})
 while state['epoch']<=config['epochs'] and state['bad_epochs']<2:
  epoch=state['epoch'];order=torch.randperm(len(ds),generator=torch.Generator().manual_seed(seed+epoch)).tolist()[state['cursor']:]
  loader=DataLoader(ds,batch_size=16,sampler=order,generator=torch.Generator().manual_seed(777+epoch));model.train()
  for b,g in enumerate(loader):
   g=g.to(device);opt.zero_grad(set_to_none=True);s=model(g);loss=F.cross_entropy(s,g['patient'].y);assert torch.isfinite(loss);loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5);opt.step();n=len(g['patient'].y)
   state['cursor']+=n;state['seen']+=n;state['loss_sum']+=float(loss.detach())*n
   if (b+1)%500==0 or state['cursor']==len(ds):
    checkpoint();save(out/'progress.json',{'phase':'training','epoch':epoch,'processed':state['cursor'],'fit_n':len(ds)});print(f'{variant} epoch {epoch}: {state["cursor"]}/{len(ds)}',flush=True)
  metrics=evaluate(model,vd,device,unique);state['history'].append({'epoch':epoch,'train_loss':state['loss_sum']/state['seen'],'dev':{k:v for k,v in metrics.items() if k not in ['classes','confusion_matrix']}})
  if metrics['loss']<state['best_loss']:
   state['best_loss']=metrics['loss'];state['best_epoch']=epoch;state['bad_epochs']=0
   atomic_checkpoint(out/'best_model.pt',{'model_state':model.state_dict(),'epoch':epoch,'config':config,'classes':enc.classes});save(out/'best_dev.json',metrics)
  else:state['bad_epochs']+=1
  print(json.dumps({'variant':variant,'epoch':epoch,'dev_loss':metrics['loss'],'acute_recall':metrics['pair'][A]['recall'],'chronic_recall':metrics['pair'][C]['recall']}),flush=True)
  state.update(epoch=epoch+1,cursor=0,seen=0,loss_sum=0.);checkpoint()
 save(out/'results.json',{'config':config,'best_epoch':state['best_epoch'],'best':read(out/'best_dev.json'),'history':state['history'],'parameters':sum(p.numel() for p in model.parameters()),'seconds':state['seconds'],'official_validation_used':False,'confirm_evaluated':False,'test_used':False})
 save(out/'progress.json',{'phase':'completed','best_epoch':state['best_epoch']});compare(root)
def main():
 p=argparse.ArgumentParser();p.add_argument('--variant',choices=['all']+VARIANTS,default='all');p.add_argument('--seed',type=int,default=42);p.add_argument('--smoke',action='store_true');args=p.parse_args()
 with FileLock(str(BASE/'run.lock'),timeout=0):
  for v in VARIANTS if args.variant=='all' else [args.variant]:run(v,args.seed,args.smoke)
if __name__=='__main__':main()
