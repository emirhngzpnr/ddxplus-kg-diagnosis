from collections import Counter
import json
from pathlib import Path
D=Path(__file__).resolve().parent
rs=json.loads((D/'vaka.json').read_text())
ref={r['id']:r for r in json.loads((D/'akut.json').read_text())}
f=[Counter(),Counter(),Counter()]
for r in rs:
 g=2 if r['id'] not in ref else int(ref[r['id']]['base'][0]!=r['target'])
 f[g].update(set(r['tokens']))
rows=[[k,*[round(100*z[k]/n,2) for z,n in zip(f,[1539,327,2717])],f[0][k]+f[1][k]] for k in set(f[0])|set(f[1]) if '_@_' in k]
rows.sort(key=lambda r:(-abs(r[1]-r[2]),r[0]))
print(rows[:10])
(D/'cevaplar.json').write_text(json.dumps(rows))
