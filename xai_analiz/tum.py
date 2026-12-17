from pathlib import Path
import json,sys,torch,hashlib
from torch_geometric.data import Batch
D=Path(__file__).resolve().parent
R=D.parent
sys.path.insert(0,str(R))
from runtime.inference import verify_metadata,DEFAULT_CHECKPOINT,validate_patient
from runtime.model import Encoder,KGGraphSAGE
torch.set_num_threads(4)
assert hashlib.sha256(DEFAULT_CHECKPOINT.read_bytes()).hexdigest()==verify_metadata()['checkpoint_sha256']
e=Encoder(R/'metadata')
import sqlite3
A='Chronic rhinosinusitis'
db=D.parent/'local_data/patients.sqlite'
with sqlite3.connect(db.as_uri()+'?mode=ro',uri=True) as con:
    rs=[json.loads(x) for x, in con.execute("SELECT record FROM patients WHERE split='validate' AND json_extract(record,'$.target')=? ORDER BY idx",(A,))]
assert len(rs)==len({r['id'] for r in rs})==2717 and all(r['id'].startswith('validate:') and r['target']==A for r in rs)
m=KGGraphSAGE(e,e.graph(validate_patient(rs[0],e)).edge_types)
ck=torch.load(DEFAULT_CHECKPOINT,map_location='cpu',weights_only=True)
assert ck['classes']==e.classes and ck['value_tokens']==e.tokens and ck['evidence_codes']==e.codes and ck['epoch']==4
m.load_state_dict(ck['model_state']);m.eval()
from collections import defaultdict,Counter
rs+=[r for r in json.loads((D/'vaka.json').read_text()) if r['target']=='Acute rhinosinusitis']
ref={r['id']:r for f in ['akut','kronik'] for r in json.loads((D/(f+'.json')).read_text())}
assert len(ref)==len(rs)==4583
def tasks():
 for r in rs:
    p=validate_patient(r,e)
    for code in ['base']+sorted(set(t.split('_@_')[0] for t in p['tokens'])):
        q=[t for t in p['tokens'] if t.split('_@_')[0]!=code]
        assert q
        yield e.graph(dict(p,tokens=q)),r['id'],code,e.classes.index(r['target'])
from itertools import islice
it=tasks()
out=defaultdict(dict)
with torch.inference_mode():
 while chunk:=list(islice(it,64)):
    z=m(Batch.from_data_list([x[0] for x in chunk]))
    scores=z.softmax(1)
    for j,(_,rid,k,t) in enumerate(chunk):
        pred=e.classes[int(z[j].argmax())]
        if k in ('base','E_58','E_59'):
            assert pred==ref[rid][k.replace('E_','')][0],(rid,k)
        out[rid][k]=[pred,float(scores[j,t])]
    if len(out)%500<4:print(len(out),flush=True)
(D/'tum.json').write_text(json.dumps(out))
