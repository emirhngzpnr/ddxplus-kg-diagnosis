"""Compare frozen checkpoints on training acute/chronic cohorts. No test access."""
from pathlib import Path
import sys,json,sqlite3,collections,hashlib
import torch
from torch_geometric.loader import DataLoader
WORK=Path(__file__).resolve().parent.parent
ROOT=Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks'
sys.path.insert(0,str(WORK/'graphsage_residual'))
from residual_model import KGGraphSAGE as Residual
from train_pilot import Encoder,KGGraphSAGE
OUT=Path(__file__).resolve().parent/'outputs'
A='Acute rhinosinusitis';C='Chronic rhinosinusitis'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def main():
 OUT.mkdir(parents=True,exist_ok=True);torch.set_num_threads(4)
 defs=read(WORK/'rhinosinusitis_followup/outputs/diagnostics.json')['unique_tokens_observed_in_training'];unique=set(defs[A]+defs[C])
 db=ROOT/'graphsage_full/data/patients.sqlite'
 with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as con:
  rows=[json.loads(raw) for (raw,) in con.execute("SELECT record FROM patients WHERE split='train' AND json_extract(record,'$.target') IN (?,?) ORDER BY idx",(A,C))]
 enc=Encoder(ROOT/'graphsage_full/data');device='cuda' if torch.cuda.is_available() else 'cpu'
 models={};hashes={}
 for name,cls,path in [('original',KGGraphSAGE,ROOT/'graphsage_full/outputs/best_model.pt'),('weighted',KGGraphSAGE,ROOT/'graphsage_weighted/outputs/best_model.pt'),('residual',Residual,WORK/'graphsage_residual/outputs/best_model.pt')]:
  m=cls(enc,enc.graph(rows[0]).edge_types).to(device);m.load_state_dict(torch.load(path,map_location=device,weights_only=True)['model_state']);m.eval();models[name]=m;hashes[name]=hashlib.sha256(path.read_bytes()).hexdigest()
 class Data(torch.utils.data.Dataset):
  def __len__(self):return len(rows)
  def __getitem__(self,i):return enc.graph(rows[i])
 predictions={k:[] for k in models}
 print(json.dumps({'train_records':len(rows),'device':device}),flush=True)
 with torch.no_grad():
  for j,g in enumerate(DataLoader(Data(),batch_size=16,shuffle=False)):
   g=g.to(device)
   for name,m in models.items():predictions[name].extend(m(g).argmax(1).cpu().tolist())
   if j%500==0:print('Processed '+str(len(predictions['original'])),flush=True)
 summary={};patient=[]
 for i,r in enumerate(rows):
  group='shared_support' if not unique.intersection(r['tokens']) else 'distinct_token'
  hard=not any(t in ('E_91','E_209') for t in r['tokens'])
  rr={'id':r['id'],'target':r['target'],'group':group,'hard':hard,'predictions':{name:enc.classes[p[i]] for name,p in predictions.items()}};patient.append(rr)
  for name,p in predictions.items():
   for subgroup in ['all',group]+(['no_E91_E209'] if hard else []):
    key=name+'|'+r['target']+'|'+subgroup
    z=summary.setdefault(key,{'n':0,'correct':0});z['n']+=1;z['correct']+=int(enc.classes[p[i]]==r['target'])
 for z in summary.values():z['recall']=z['correct']/z['n'];z['wrong']=z['n']-z['correct']
 result={'groups':summary,'checkpoint_sha256':hashes,'test_accessed':False,'training_performed':False,'note':'In-sample training diagnostics; not an independent validation result. Shared-support definition fixed by earlier training-only token support.'}
 (OUT/'summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
 (OUT/'patient_predictions.json').write_text(json.dumps(patient,ensure_ascii=False),encoding='utf-8')
 print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
if __name__=='__main__':main()
