"""Descriptive support and threshold sensitivity, not a trained alternative model."""
from analyze import *
def main():
 rows=read(OUT/'paired_patient_records.json');features=read(OUT/'token_profiles.json')
 unique={d:set() for d in [A,C]}
 for f in features:
  if f['train_acute']['present'] and not f['train_chronic']['present']:unique[A].add(f['token'])
  if f['train_chronic']['present'] and not f['train_acute']['present']:unique[C].add(f['token'])
 db=ROOT/'graphsage_full/data/patients.sqlite';counts=collections.defaultdict(collections.Counter)
 with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as conn:
  for (raw,) in conn.execute("SELECT record FROM patients WHERE split='train' AND json_extract(record,'$.target') IN (?,?)",(A,C)):
   r=json.loads(raw);distinct=bool(set(r['tokens']) & (unique[A]|unique[C]));counts['training'][r['target']+'|'+('distinct_token' if distinct else 'shared_support_only')]+=1
 for r in rows:
  distinct=bool(set(r['tokens']) & (unique[A]|unique[C]));counts['validation'][r['target']+'|'+('distinct_token' if distinct else 'shared_support_only')]+=1
 sensitivity=[]
 for threshold in [.5,.45,.4,.35,.3,.25,.2,.15,.1]:
  counts2=collections.Counter()
  for r in rows:
   top=r['top3'];p={x['disease']:x['score'] for x in top}
   pred=top[0]['disease']
   if pred in [A,C] and A in p and C in p:pred=A if p[A]/(p[A]+p[C])>=threshold else C
   counts2[(r['target'],pred)]+=1
  atp=counts2[A,A];ctp=counts2[C,C];apred=sum(n for (truth,pred),n in counts2.items() if pred==A)
  sensitivity.append({'threshold':threshold,'acute_correct':atp,'acute_recall':atp/1866,'chronic_correct':ctp,'chronic_recall':ctp/2717,'acute_precision_within_pair_only':atp/apred})
 result={'unique_tokens_observed_in_training':{d:sorted(v) for d,v in unique.items()},'support_counts':{k:dict(v) for k,v in counts.items()},'baseline_pair_threshold_sensitivity':sensitivity,'note':'Descriptive training support does not prove clinical specificity or irreducible errors. Validation threshold sweep is diagnostic only, not a selected/deployed threshold. Only true acute/chronic cases, not all-class evaluation.'}
 save('diagnostics.json',result);print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
