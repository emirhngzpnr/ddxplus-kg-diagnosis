"""Fresh train-only pilot partition and audits. Never reads official validation/test."""
from common import *
import sqlite3,heapq,collections
def main():
 data=BASE/'data';data.mkdir(exist_ok=True)
 if (data/'manifest.json').exists():print('Prepared data exists; not overwritten.');return
 rows={k:[] for k in ['fit','dev','confirm']};heaps={}
 db=ROOT/'graphsage_full/data/patients.sqlite'
 with sqlite3.connect(f'file:{db.as_posix()}?mode=ro',uri=True) as conn:
  for (raw,) in conn.execute("SELECT record FROM patients WHERE split='train' ORDER BY idx"):
   r=json.loads(raw);h=signature(r);bucket=int(hashlib.sha256(('readout-v1:'+h).encode()).hexdigest()[:8],16)%10
   part='dev' if bucket==0 else 'confirm' if bucket==1 else 'fit'
   if r['target'] in [A,C]:rows[part].append(r)
   else:
    heap=heaps.setdefault((part,r['target']),[]);cap=512 if part=='fit' else 64
    item=(-int(h,16),r['id'],r)
    if len(heap)<cap:heapq.heappush(heap,item)
    elif item[:2]>heap[0][:2]:heapq.heapreplace(heap,item)
 for (part,_),heap in heaps.items():rows[part].extend(x[2] for x in heap)
 for v in rows.values():v.sort(key=lambda r:r['id'])
 sets={k:{signature(r) for r in v} for k,v in rows.items()}
 assert not sets['fit']&sets['dev'] and not sets['fit']&sets['confirm'] and not sets['dev']&sets['confirm']
 for k,v in rows.items():save(data/(k+'.json'),v)
 tokens={d:{t for r in rows['fit'] if r['target']==d for t in r['tokens']} for d in [A,C]}
 unique=tokens[A]^tokens[C]
 manifest={'source':'original train only','counts':{k:len(v) for k,v in rows.items()},'class_counts':{k:dict(collections.Counter(r['target'] for r in v)) for k,v in rows.items()},'zero_cross_partition_exact_input_overlap':True,'fit_unique_pair_tokens':sorted(unique),'hashes':{k:sha(data/(k+'.json')) for k in rows},'official_validation_used':False,'test_used':False,'confirm_policy':'Not evaluated during exploratory runs. All new models start from scratch. Parent train source was used by older models; not a pristine final test.'}
 save(data/'manifest.json',manifest);print(json.dumps(manifest['counts']),flush=True)
if __name__=='__main__':main()
