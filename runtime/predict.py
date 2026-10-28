from pathlib import Path
import argparse,json,hashlib
import torch
from .model import Encoder,KGGraphSAGE
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--checkpoint',type=Path,default=ROOT/'artifacts/residual_epoch4.pt');a=p.parse_args()
    manifest=json.loads((ROOT/'metadata/model_manifest.json').read_text(encoding='utf-8'))
    if not a.checkpoint.is_file():p.error('Model missing: ask Emirhan for residual_epoch4.pt and put it in artifacts/. See docs/KURULUM.md.')
    if hashlib.sha256(a.checkpoint.read_bytes()).hexdigest()!=manifest['checkpoint_sha256']:p.error('Checkpoint SHA256 mismatch.')
    for n,d in manifest['metadata_sha256'].items():
        if hashlib.sha256((ROOT/'metadata'/n).read_bytes()).hexdigest()!=d:p.error('Metadata mismatch: '+n)
    x=json.loads(a.input.read_text(encoding='utf-8-sig'))
    if not isinstance(x.get('age'),(int,float)) or not 0<=x['age']<=120:p.error('age must be numeric in 0..120')
    if x.get('sex') not in ['M','F']:p.error('sex must be M or F')
    e=Encoder(ROOT/'metadata')
    if not isinstance(x.get('tokens'),list) or not x['tokens'] or any(not isinstance(t,str) or t not in e.tid for t in x['tokens']):p.error('tokens must be a nonempty list of known DDXPlus tokens')
    torch.set_num_threads(4);g=e.graph(x);m=KGGraphSAGE(e,g.edge_types)
    ck=torch.load(a.checkpoint,map_location='cpu',weights_only=True)
    assert ck['classes']==e.classes and ck['evidence_codes']==e.codes and ck['value_tokens']==e.tokens
    m.load_state_dict(ck['model_state']);m.eval()
    with torch.inference_mode():logits=m(g)[0];indices=logits.topk(5).indices;values=logits.softmax(0)[indices]
    print(json.dumps({'epoch':ck['epoch'],'top5':[{'disease':e.classes[i],'score':v} for i,v in zip(indices.tolist(),values.tolist())],'note':'Uncalibrated model scores; synthetic-data research model.'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()

