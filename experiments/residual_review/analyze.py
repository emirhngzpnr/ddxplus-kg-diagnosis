"""Patient-level residual validation audit; no training or test reads."""
from pathlib import Path
import sys,json,sqlite3,collections,hashlib,time
import torch
from torch_geometric.loader import DataLoader
WORK=Path(__file__).resolve().parent.parent
ROOT=Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks'
sys.path.insert(0,str(WORK/'graphsage_residual'))
from residual_model import KGGraphSAGE
from train_pilot import Encoder,KGGraphSAGE as Original
OUT=Path(__file__).resolve().parent/'outputs'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(n,x):(OUT/n).write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def prediction(s,classes,target):
 rank=sorted(range(len(s)),key=lambda i:s[i],reverse=True)
 return {'prediction':classes[rank[0]],'true_rank':rank.index(classes.index(target))+1,'top5':[{'disease':classes[i],'score':s[i]} for i in rank[:5]]}
def main():
 OUT.mkdir(exist_ok=True,parents=True);torch.set_num_threads(4)
 expected=read(WORK/'graphsage_residual/outputs/best_validation.json');classes=expected['classes'];cm=expected['confusion_matrix']
 selected=[c for i,c in enumerate(classes) if sum(cm[i])-cm[i][i]>0]
 db=ROOT/'graphsage_full/data/patients.sqlite'
 with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as con:
  rows=[json.loads(raw) for (raw,) in con.execute("SELECT record FROM patients WHERE split='validate' AND json_extract(record,'$.target') IN ("+','.join('?' for _ in selected)+") ORDER BY idx",selected)]
 enc=Encoder(ROOT/'graphsage_full/data');device='cuda' if torch.cuda.is_available() else 'cpu'
 ck=WORK/'graphsage_residual/outputs/best_model.pt';model=KGGraphSAGE(enc,enc.graph(rows[0]).edge_types).to(device)
 model.load_state_dict(torch.load(ck,map_location=device,weights_only=True)['model_state']);model.eval()
 class Data(torch.utils.data.Dataset):
  def __len__(self):return len(rows)
  def __getitem__(self,i):return enc.graph(rows[i])
 scores=[];print(json.dumps({'selected_classes':selected,'records':len(rows),'device':device}),flush=True)
 with torch.no_grad():
  for j,g in enumerate(DataLoader(Data(),batch_size=16,shuffle=False)):
   scores.extend(model(g.to(device)).softmax(1).cpu().tolist())
   if j%500==0:print('Processed '+str(len(scores)),flush=True)
 for r,s in zip(rows,scores):r['residual']=prediction(s,classes,r['target'])
 for d in selected:
  count=collections.Counter(r['residual']['prediction'] for r in rows if r['target']==d)
  assert all(count[c]==cm[classes.index(d)][i] for i,c in enumerate(classes)),d
 exceptional=[r for r in rows if r['residual']['true_rank']>5]
 assert len(exceptional)==1
 oldrows={r['id']:r for r in read(WORK/'rhinosinusitis_followup/outputs/paired_patient_records.json')}
 acute=[r for r in rows if r['target']=='Acute rhinosinusitis']
 transitions=collections.Counter();allwrong=[];disagree=[]
 for r in acute:
  old=oldrows[r['id']];r['baseline']={'prediction':old['prediction'],'top3':old['top3']};r['weighted']={'prediction':old['new_prediction'],'top3':old['new_top3']}
  wc=old['new_correct'];rc=r['residual']['prediction']==r['target'];transitions[('correct' if wc else 'wrong')+'_to_'+('correct' if rc else 'wrong')]+=1
  if not wc and not rc:allwrong.append(r['id'])
  if wc!=rc:disagree.append(r)
 for r in exceptional:
  for name,folder in [('baseline','graphsage_full'),('weighted','graphsage_weighted')]:
   other=Original(enc,enc.graph(r).edge_types).to(device);other.load_state_dict(torch.load(ROOT/folder/'outputs/best_model.pt',map_location=device,weights_only=True)['model_state']);other.eval()
   with torch.no_grad():s=other(enc.graph(r).to(device)).softmax(1)[0].cpu().tolist()
   r[name]=prediction(s,classes,r['target'])
  r['decoded']=[]
  for t in r['tokens']:
   code,*v=t.split('_@_',1);m=enc.e[code];val=v[0] if v else '1'
   r['decoded'].append({'token':t,'question':m['question_en'],'answer':m['value_meaning'].get(val,{}).get('en','Yes / present' if m['data_type']=='B' else val),'default':str(m['default_value'])==val})
 summary={'records_evaluated':len(rows),'selected_classes':selected,'all_selected_confusion_rows_match':True,'weighted_to_residual_acute':dict(transitions),'shared_acute_errors':len(allwrong),'disagreement_ids':[r['id'] for r in disagree],'outside_top5_ids':[r['id'] for r in exceptional],'test_accessed':False,'training_performed':False,'residual_checkpoint_sha256':hashlib.sha256(ck.read_bytes()).hexdigest()}
 save('summary.json',summary);save('acute_records.json',acute);save('acute_disagreements.json',disagree);save('outside_top5.json',exceptional)
 save('selected_validation_predictions.json',rows)
 print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True);print(json.dumps(exceptional,ensure_ascii=False,indent=2),flush=True)
if __name__=='__main__':main()
