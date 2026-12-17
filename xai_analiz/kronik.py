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
out=[]
with torch.inference_mode():
 for i in range(0,len(rs),8):
    gs=[]; rows=[]
    for r in rs[i:i+8]:
        p=validate_patient(r,e)
        row={'id':r['id'],'answers':[t for t in p['tokens'] if t.split('_@_')[0] in ('E_58','E_59')]}
        rows.append(row)
        for cut in [(),('E_58',),('E_59',),('E_58','E_59')]:
            gs.append(e.graph(dict(p,tokens=[t for t in p['tokens'] if t.split('_@_')[0] not in cut])))
    z=m(Batch.from_data_list(gs));scores=z.softmax(1)[:,e.classes.index(A)].tolist();w=z.argmax(1).tolist()
    for j,row in enumerate(rows):
        for k,key in enumerate(['base','58','59','both']):
            row[key]=[e.classes[w[4*j+k]],scores[4*j+k]]
        assert row['base'][0]==A,row['id']
        out.append(row)
    if i%400==0:print(i,flush=True)
assert sum(r['base'][0]==A for r in out)==2717
(D/'kronik.json').write_text(json.dumps(out,indent=1),encoding='utf8')

