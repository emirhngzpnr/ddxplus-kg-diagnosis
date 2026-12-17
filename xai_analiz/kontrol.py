from pathlib import Path
from collections import defaultdict,Counter
import sqlite3,json
D=Path(__file__).resolve().parent
db=D.parent/'local_data/patients.sqlite'
groups=defaultdict(Counter); data=[]
with sqlite3.connect(db.as_uri()+'?mode=ro',uri=True) as con:
 for x, in con.execute("SELECT record FROM patients WHERE split='validate'"):
    r=json.loads(x);groups[r['age'],r['sex'],tuple(sorted(r['tokens']))][r['target']]+=1
    if r['target'] in ['Acute rhinosinusitis','Chronic rhinosinusitis']:data.append(r)
assert len(data)==4583 and sum(map(lambda c:sum(c.values()),groups.values()))==132448
print(len(groups),sum(len(c)>1 for c in groups.values()))
print([dict(c) for c in groups.values() if len(c)>1][:5])
(D/'kontrol.json').write_text(json.dumps(dict(unique=len(groups),conflicts=[dict(c) for c in groups.values() if len(c)>1])))
(D/'vaka.json').write_text(json.dumps(data))
