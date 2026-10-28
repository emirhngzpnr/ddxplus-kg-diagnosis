from pathlib import Path
import sys,json,hashlib
ROOT=Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks'
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'graphsage_pilot'))
from train_pilot import Encoder,KGGraphSAGE as Original
A='Acute rhinosinusitis';C='Chronic rhinosinusitis'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def signature(r):return hashlib.sha256(json.dumps([r['age'],r['sex'],sorted(r['tokens'])],ensure_ascii=False).encode()).hexdigest()
