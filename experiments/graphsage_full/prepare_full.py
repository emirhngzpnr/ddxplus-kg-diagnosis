"""Prepare full train/validate records on disk. Never opens test archive."""
from pathlib import Path
import ast,csv,hashlib,io,json,sqlite3,zipfile,shutil
BASE=Path(__file__).resolve().parent
RAW=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\data\raw')
AUDIT=BASE.parent/'graphsage_audit/outputs'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):
    tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(p)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def prepare():
    data=BASE/'data';data.mkdir(exist_ok=True)
    if (data/'ready.json').exists():
        if not (data/'patients.sqlite').exists():raise RuntimeError('Prepared database is missing.')
        return
    audit=read(AUDIT/'source_manifest.json')
    excluded={int(r['id'].split(':')[1]) for r in read(AUDIT/'exclude_train_matching_validation.json')};assert len(excluded)==5525
    identity={'source_archives':{s:audit['splits'][s]['archive_sha256'] for s in ['train','validate']},'exclusions_sha256':sha(AUDIT/'exclude_train_matching_validation.json')}
    identity_file=data/'preparation_identity.json'
    if identity_file.exists():assert read(identity_file)==identity,'Preparation inputs changed.'
    else:save(identity_file,identity)
    for name in ['classes.json','release_conditions.json','release_evidences.json']:
        source=BASE.parent/'graphsage_pilot/data'/name
        if (data/name).exists():assert sha(source)==sha(data/name)
        else:shutil.copy2(source,data/name)
    c=sqlite3.connect(data/'patients.sqlite')
    c.execute('CREATE TABLE IF NOT EXISTS patients(split TEXT, idx INTEGER, record TEXT, PRIMARY KEY(split,idx))')
    c.execute('CREATE TABLE IF NOT EXISTS progress(split TEXT PRIMARY KEY, last_source INTEGER, kept INTEGER, complete INTEGER)')
    c.commit()
    for split,expected in [('train',1020077),('validate',132448)]:
        state=c.execute('SELECT last_source,kept,complete FROM progress WHERE split=?',(split,)).fetchone() or (-1,0,0)
        if state[2]:continue
        path=RAW/f'release_{split}_patients.zip'
        print(f'Checking source archive: {split}',flush=True)
        assert sha(path)==identity['source_archives'][split],'Source archive changed since audit.'
        last,kept,_=state;batch=[]
        with zipfile.ZipFile(path) as z:
            with z.open(f'release_{split}_patients') as f:
                for source_idx,row in enumerate(csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'))):
                    if source_idx<=last:continue
                    if not (split=='train' and source_idx in excluded):
                        r={'id':f'{split}:{source_idx}','age':int(row['AGE']),'sex':row['SEX'],'tokens':ast.literal_eval(row['EVIDENCES']),'target':row['PATHOLOGY']}
                        batch.append((split,kept,json.dumps(r)));kept+=1
                    if (source_idx+1)%10000==0:
                        c.executemany('INSERT INTO patients VALUES(?,?,?)',batch);batch=[]
                        c.execute('INSERT OR REPLACE INTO progress VALUES(?,?,?,0)',(split,source_idx,kept));c.commit()
                    if (source_idx+1)%100000==0:print(f'Preparing {split}: scanned {source_idx+1:,}, retained {kept:,}',flush=True)
        assert kept==expected
        c.executemany('INSERT INTO patients VALUES(?,?,?)',batch)
        c.execute('INSERT OR REPLACE INTO progress VALUES(?,?,?,1)',(split,source_idx,kept));c.commit()
    counts=dict(c.execute('SELECT split,COUNT(*) FROM patients GROUP BY split'));assert counts=={'train':1020077,'validate':132448}
    c.close();save(data/'ready.json',{'counts':counts,'test_accessed':False,**identity,'metadata_sha256':{n:sha(data/n) for n in ['classes.json','release_conditions.json','release_evidences.json']},'database_sha256':sha(data/'patients.sqlite')})
    print('Data ready. Test archive was not opened.',flush=True)
if __name__=='__main__':prepare()
