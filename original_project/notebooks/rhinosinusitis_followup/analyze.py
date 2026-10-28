"""Read-only checkpoint comparison on development validation; never opens test data."""
from pathlib import Path
import json, sys, sqlite3, collections, hashlib
import torch
from torch_geometric.loader import DataLoader
ROOT=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks')
OUT=Path(__file__).resolve().parent/'outputs'
sys.path.insert(0,str(ROOT/'graphsage_pilot'))
from train_pilot import Encoder, KGGraphSAGE
A='Acute rhinosinusitis'; C='Chronic rhinosinusitis'
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def save(name,obj): (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
def sig(r): return tuple(sorted(r['tokens']))
def main():
 OUT.mkdir(parents=True,exist_ok=True);torch.set_num_threads(4)
 rows=read(ROOT/'rhinosinusitis_review/outputs/validation_pair_records.json')
 enc=Encoder(ROOT/'graphsage_full/data');device='cuda' if torch.cuda.is_available() else 'cpu'
 model=KGGraphSAGE(enc,enc.graph(rows[0]).edge_types).to(device)
 hashes={}
 for run in ['graphsage_full','graphsage_weighted']:
  p=ROOT/run/'outputs/best_model.pt';hashes[run]=hashlib.sha256(p.read_bytes()).hexdigest()
 model.load_state_dict(torch.load(ROOT/'graphsage_weighted/outputs/best_model.pt',map_location=device,weights_only=True)['model_state']);model.eval()
 class Data(torch.utils.data.Dataset):
  def __len__(self):return len(rows)
  def __getitem__(self,i):return enc.graph(rows[i])
 scores=[]
 with torch.no_grad():
  for g in DataLoader(Data(),batch_size=16,shuffle=False):scores.extend(model(g.to(device)).softmax(1).cpu().tolist())
 for r,s in zip(rows,scores):
  ranks=sorted(range(len(s)),key=lambda i:s[i],reverse=True)
  r['new_prediction']=enc.classes[ranks[0]];r['new_correct']=r['target']==r['new_prediction']
  r['new_top3']=[{'disease':enc.classes[i],'score':s[i]} for i in ranks[:3]]
  r['transition']=('correct' if r['correct'] else 'wrong')+'_to_'+('correct' if r['new_correct'] else 'wrong')
 cm=read(ROOT/'graphsage_weighted/outputs/best_validation.json')['confusion_matrix']
 for d in [A,C]:
  actual=collections.Counter(r['new_prediction'] for r in rows if r['target']==d)
  assert all(actual[v]==cm[enc.classes.index(d)][i] for i,v in enumerate(enc.classes))
 train=[]
 db=ROOT/'graphsage_full/data/patients.sqlite'
 with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as conn:
  for (raw,) in conn.execute("SELECT record FROM patients WHERE split='train' AND json_extract(record,'$.target') IN (?,?)",(A,C)):train.append(json.loads(raw))
 signatures=collections.defaultdict(collections.Counter)
 fullsignatures=collections.defaultdict(collections.Counter)
 counts={d:collections.Counter(t for r in train if r['target']==d for t in set(r['tokens'])) for d in [A,C]}
 for r in train:
  signatures[sig(r)][r['target']]+=1
  fullsignatures[(r['age'],r['sex'],sig(r))][r['target']]+=1
 for r in rows:
  r['train_same_tokens_counts']=dict(signatures.get(sig(r),{}))
  r['train_same_full_input_counts']=dict(fullsignatures.get((r['age'],r['sex'],sig(r)),{}))
  r['tokens_unseen_in_train_other_class']=[t for t in r['tokens'] if counts[C if r['target']==A else A][t]==0]
 groups={}
 for d in [A,C]:
  sub=[r for r in rows if r['target']==d]
  groups[d]={'n':len(sub),'transitions':dict(collections.Counter(r['transition'] for r in sub)),
   'remaining_error_predictions':dict(collections.Counter(r['new_prediction'] for r in sub if not r['new_correct'])),
   'remaining_errors_with_opposite_train_token_match':sum(bool(r['train_same_tokens_counts'].get(C if d==A else A)) for r in sub if not r['new_correct']),
   'remaining_errors_with_class_unique_token':sum(bool(r['tokens_unseen_in_train_other_class']) for r in sub if not r['new_correct'])}
 features=[]
 for t in sorted(set(counts[A])|set(counts[C])):
  code,*v=t.split('_@_',1);m=enc.e[code];val=v[0] if v else '1'
  item={'token':t,'question':m['question_en'],'answer':m['value_meaning'].get(val,{}).get('en',val)}
  for d,name in [(A,'acute'),(C,'chronic')]:
   tr=[r for r in train if r['target']==d];item['train_'+name]={'n':len(tr),'present':counts[d][t]}
  for name,pred in [('fixed',lambda r:r['target']==A and r['transition']=='wrong_to_correct'),('regressed',lambda r:r['target']==A and r['transition']=='correct_to_wrong'),('persistent',lambda r:r['target']==A and r['transition']=='wrong_to_wrong'),('hard_correct',lambda r:r['target']==A and r['hard'] and r['new_correct'])]:
   sub=[r for r in rows if pred(r)];item[name]={'n':len(sub),'present':sum(t in r['tokens'] for r in sub)}
  features.append(item)
 summary={'groups':groups,'train_token_signatures_shared_across_classes':sum(bool(v[A] and v[C]) for v in signatures.values()),'full_input_matches_to_train':sum(bool(r['train_same_full_input_counts']) for r in rows),'checkpoint_hashes':hashes,'test_accessed':False,'training_performed':False,'weighted_predictions_match_saved_confusion':True}
 save('summary.json',summary);save('paired_patient_records.json',rows);save('token_profiles.json',features)
 print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
