from pathlib import Path
import json,sqlite3,hashlib
import torch
from torch_geometric.loader import DataLoader
from train import Patients,Encoder,KGGraphSAGE,read,save
BASE=Path(__file__).resolve().parent
def main():
    enc=Encoder(BASE/'data');train=Patients(BASE/'data/patients.sqlite','train',enc);val=Patients(BASE/'data/patients.sqlite','validate',enc)
    with sqlite3.connect(BASE/'data/patients.sqlite') as c:
        v={r[0] for r in c.execute("SELECT signature FROM patients WHERE split='validate'")}
        t={i:s for i,s in c.execute("SELECT idx,signature FROM patients WHERE split='train'")}
    assert not {t[i] for i in train.indices}&v
    assert len(train)==49977 and len(val)==10000
    gs=[val[i] for i in range(2)];batch=next(iter(DataLoader(gs,batch_size=2)))
    for kind in ['observation','evidence','disease']:assert torch.equal(batch[kind].node_id,torch.cat([g[kind].node_id for g in gs]))
    ck=torch.load(BASE/'outputs/best_model.pt',weights_only=True,map_location='cpu');model=KGGraphSAGE(enc,gs[0].edge_types);model.load_state_dict(ck['model_state']);model.eval()
    with torch.no_grad():assert torch.allclose(model(batch),torch.cat([model(g) for g in gs]),atol=1e-5,rtol=1e-5)
    cm=torch.zeros(49,49,dtype=torch.long);hits=[0,0,0];n=0
    with (BASE/'outputs/validation_predictions.jsonl').open() as f:
        for i,line in enumerate(f):
            p=json.loads(line);r=val.record(i);assert p['id']==r['id'] and p['target']==r['target']
            s=p['scores'];assert len(s)==49 and abs(sum(s)-1)<1e-5
            top=[enc.classes[j] for j in sorted(range(49),key=lambda j:s[j],reverse=True)[:5]];assert top==p['top5']
            for j,k in enumerate([1,3,5]):hits[j]+=r['target'] in top[:k]
            cm[enc.classes.index(r['target']),enc.classes.index(top[0])]+=1;n+=1
    assert n==10000
    result=read(BASE/'outputs/results.json')['best_validation']
    for j,k in enumerate([1,3,5]):assert abs(hits[j]/n-result[f'top{k}'])<1e-8
    f1=(2*cm.diag()/(cm.sum(0)+cm.sum(1)).clamp(min=1)).mean().item();assert abs(f1-result['macro_f1'])<1e-6
    save(BASE/'outputs/verification.json',{'effective_input_overlap':0,'batch_identity_and_prediction_check':True,'all_prediction_ids_and_scores_checked':True,'recomputed_topk_and_macro_f1_match':True,'validation_n':n,'topk_counts':hits})
    print('All verification checks passed.',hits)
if __name__=='__main__':main()
