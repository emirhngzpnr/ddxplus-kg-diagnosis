"""Full train/validate input audit. Test archive is never opened."""
from pathlib import Path
import ast,collections,csv,hashlib,io,json,sqlite3,time,zipfile
BASE=Path(__file__).resolve().parent
RAW=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\data\raw')
SPLITS=('train','validate')
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def main():
    out=BASE/'outputs';out.mkdir(parents=True,exist_ok=True);db=out/'train_validate_index.sqlite'
    if db.exists():raise RuntimeError('Index exists; preserve completed/partial run instead of overwriting.')
    start=time.perf_counter();conn=sqlite3.connect(db)
    conn.execute('CREATE TABLE records(split TEXT, idx INTEGER, signature BLOB, label TEXT, PRIMARY KEY(split,idx))')
    manifest={'opened_source_archives':[],'test_accessed':False,'signature':'SHA256(JSON([int(age),sex,sorted(tokens)])); label excluded','splits':{}}
    for split in SPLITS:
        path=RAW/f'release_{split}_patients.zip'
        manifest['opened_source_archives'].append(str(path))
        counts=collections.Counter();batch=[]
        with zipfile.ZipFile(path) as z:
            with z.open(f'release_{split}_patients') as f:
                for i,row in enumerate(csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'))):
                    tokens=ast.literal_eval(row['EVIDENCES']);sig=hashlib.sha256(json.dumps([int(row['AGE']),row['SEX'],sorted(tokens)]).encode()).digest()
                    batch.append((split,i,sig,row['PATHOLOGY']));counts[row['PATHOLOGY']]+=1
                    if len(batch)==10000:
                        conn.executemany('INSERT INTO records VALUES(?,?,?,?)',batch);conn.commit();batch=[]
                    if (i+1)%100000==0:print(json.dumps({'split':split,'scanned':i+1,'seconds':round(time.perf_counter()-start,1)}),flush=True)
        conn.executemany('INSERT INTO records VALUES(?,?,?,?)',batch);conn.commit()
        with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        manifest['splits'][split]={'rows':sum(counts.values()),'class_counts':dict(counts),'archive_sha256':sha}
    conn.execute('CREATE INDEX sig_split_label ON records(signature,split,label)');conn.commit()
    sql="FROM records t WHERE t.split='train' AND EXISTS(SELECT 1 FROM records v WHERE v.split='validate' AND v.signature=t.signature)"
    excluded=[{'id':f'train:{i}','target':label,'signature':sig.hex()} for i,label,sig in conn.execute('SELECT t.idx,t.label,t.signature '+sql+' ORDER BY t.idx')]
    save(out/'exclude_train_matching_validation.json',excluded)
    byclass=collections.Counter(x['target'] for x in excluded)
    summary={'source_rows':{s:manifest['splits'][s]['rows'] for s in SPLITS},'test_accessed':False,
             'matching_train_rows':len(excluded),
             'matching_validation_rows':conn.execute("SELECT COUNT(*) FROM records v WHERE v.split='validate' AND EXISTS(SELECT 1 FROM records t WHERE t.split='train' AND t.signature=v.signature)").fetchone()[0],
             'shared_unique_input_signatures':conn.execute('SELECT COUNT(DISTINCT t.signature) '+sql).fetchone()[0],
             'matching_train_rows_with_different_validation_label':conn.execute("SELECT COUNT(*) FROM records t WHERE t.split='train' AND EXISTS(SELECT 1 FROM records v WHERE v.split='validate' AND v.signature=t.signature AND v.label<>t.label)").fetchone()[0],
             'within_split':{},'per_class_exclusions':dict(byclass)}
    for s in SPLITS:
        n,unique=conn.execute('SELECT COUNT(*),COUNT(DISTINCT signature) FROM records WHERE split=?',(s,)).fetchone()
        conflicts=conn.execute('SELECT COUNT(*) FROM (SELECT signature FROM records WHERE split=? GROUP BY signature HAVING COUNT(DISTINCT label)>1)',(s,)).fetchone()[0]
        summary['within_split'][s]={'rows':n,'unique_inputs':unique,'extra_duplicate_rows':n-unique,'different_label_signature_groups':conflicts}
    summary['effective_train_n_if_excluded']=summary['source_rows']['train']-len(excluded)
    assert summary['source_rows']=={'train':1025602,'validate':132448}
    # The exclusion manifest is a proposal for future training, not a mutation of source or prior runs.
    summary['policy']='For future full-validation runs, exclude matching training IDs; keep validation and source files intact. Within-split repeats retained unless separately specified.'
    with sqlite3.connect(BASE.parent/'graphsage_scale/data/patients.sqlite') as pilot:
        selected=[(i,json.loads(r)) for i,r in pilot.execute("SELECT idx,record FROM patients WHERE split='train'")]
        old_excluded={i for (i,) in pilot.execute("SELECT idx FROM patients t WHERE t.split='train' AND EXISTS(SELECT 1 FROM patients v WHERE v.split='validate' AND v.signature=t.signature)")}
    exclusion_ids={x['id'] for x in excluded}
    summary['previous_scale_training_matching_full_validation']=sum(i not in old_excluded and r['id'] in exclusion_ids for i,r in selected)
    summary['seconds']=time.perf_counter()-start
    save(out/'source_manifest.json',manifest);save(out/'duplicate_summary.json',summary)
    conn.close();print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
