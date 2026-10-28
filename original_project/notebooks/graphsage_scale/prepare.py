from pathlib import Path
import ast, csv, io, json, random, sqlite3, zipfile, hashlib, shutil
from collections import Counter
BASE=Path(__file__).resolve().parent
PILOT=BASE.parent/'graphsage_pilot'
RAW=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\data\raw')
def save(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
def main():
    data=BASE/'data';data.mkdir(exist_ok=True)
    for name in ['release_conditions.json','release_evidences.json','classes.json']:
        shutil.copy2(PILOT/'data'/name,data/name)
    db=data/'patients.sqlite'
    if db.exists():raise RuntimeError('Existing prepared data: do not overwrite.')
    conn=sqlite3.connect(db)
    conn.execute('CREATE TABLE patients(split TEXT, idx INTEGER, record TEXT, signature TEXT, PRIMARY KEY(split,idx))')
    manifest={'method':'uniform reservoir within original split; no class balancing','test_accessed':False,'splits':{}}
    for split,k,seed in [('train',50000,142),('validate',10000,143)]:
        rng=random.Random(seed);sample=[];counts=Counter()
        with zipfile.ZipFile(RAW/f'release_{split}_patients.zip') as z:
            member=f'release_{split}_patients'
            with z.open(member) as f:
                for idx,row in enumerate(csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'))):
                    counts[row['PATHOLOGY']]+=1
                    j=idx if idx<k else rng.randrange(idx+1)
                    if j<k:
                        if idx<k:sample.append((idx,row))
                        else:sample[j]=(idx,row)
        selected=Counter()
        for i,(source,row) in enumerate(sorted(sample)):
            x={'id':f'{split}:{source}','age':int(row['AGE']),'sex':row['SEX'],'tokens':ast.literal_eval(row['EVIDENCES']),'target':row['PATHOLOGY']}
            sig=hashlib.sha256(json.dumps([x['age'],x['sex'],sorted(x['tokens'])]).encode()).hexdigest()
            conn.execute('INSERT INTO patients VALUES(?,?,?,?)',(split,i,json.dumps(x),sig));selected[x['target']]+=1
        conn.commit()
        manifest['splits'][split]={'seed':seed,'source_n':sum(counts.values()),'selected_n':len(sample),'source_counts':dict(counts),'selected_counts':dict(selected)}
        print(split,len(sample),flush=True)
    conn.execute('CREATE INDEX signature_split ON patients(signature,split)');conn.commit()
    overlap=conn.execute("SELECT COUNT(*) FROM patients v WHERE v.split='validate' AND EXISTS(SELECT 1 FROM patients t WHERE t.split='train' AND t.signature=v.signature)").fetchone()[0]
    manifest['overlapping_validation_records']=overlap
    save(data/'sampling.json',manifest);conn.close()
    # Training loader excludes matching training inputs; original splits stay intact.
if __name__=='__main__':main()
