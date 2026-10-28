"""Frozen-model diagnostic: equal question weight at observation->patient aggregation.
No training, optimizer, source changes, or test access. Not a trained-model comparison.
"""
from pathlib import Path
import sys,json,collections,time
import torch
import torch.nn.functional as F
from torch_geometric.loader import DataLoader
BASE=Path(__file__).resolve().parent;SCALE=BASE.parent/'graphsage_scale'
sys.path.insert(0,str(SCALE));from train import Patients,Encoder,KGGraphSAGE,read,save

def forward(core,g,question_balanced):
    x={'patient':core.patient_project(g['patient'].x),'evidence':core.evidence_embedding(g['evidence'].node_id)+core.evidence_project(g['evidence'].x),'disease':core.disease_embedding(g['disease'].node_id),'observation':core.value_embedding(g['observation'].node_id)+core.evidence_embedding(g['observation'].evidence_id)+core.observation_project(g['observation'].x)}
    key=('observation','rev_recorded','patient');src,dst=g[key].edge_index
    if question_balanced:
        group=dst*core.evidence_embedding.num_embeddings+g['observation'].evidence_id[src]
        _,inverse,counts=torch.unique(group,return_inverse=True,return_counts=True)
        weights=1./counts[inverse].to(x['patient'].dtype)
    else:weights=torch.ones_like(dst,dtype=x['patient'].dtype)
    denom=torch.zeros(x['patient'].shape[0],device=dst.device).index_add_(0,dst,weights).clamp(min=1)
    for layer in core.layers:
        y=layer(x,g.edge_index_dict)
        conv=layer.convs[key]
        assert not conv.project and not conv.normalize and conv.root_weight
        pooled=torch.zeros_like(x['patient']).index_add_(0,dst,x['observation'][src]*weights[:,None])/denom[:,None]
        y['patient']=conv.lin_l(pooled)+conv.lin_r(x['patient'])
        x={k:F.relu(v) for k,v in y.items()} # eval mode: dropout is identity
    return core.output(x['patient'])

def metrics(scores,targets):
    rank=scores.topk(5,dim=1).indices;cm=torch.zeros(49,49,dtype=torch.long)
    for a,b in zip(targets,rank[:,0]):cm[a,b]+=1
    return {'top1':float((rank[:,0]==targets).float().mean()),'top3':float((rank[:,:3]==targets[:,None]).any(1).float().mean()),'top5':float((rank==targets[:,None]).any(1).float().mean()),'macro_f1':float((2*cm.diag()/(cm.sum(0)+cm.sum(1)).clamp(min=1)).mean()),'wrong_top1':int((rank[:,0]!=targets).sum())}

def main():
    out=BASE/'outputs';out.mkdir(exist_ok=True);torch.set_num_threads(4);start=time.perf_counter()
    enc=Encoder(SCALE/'data');val=Patients(SCALE/'data/patients.sqlite','validate',enc)
    core=KGGraphSAGE(enc,val[0].edge_types)
    core.load_state_dict(torch.load(SCALE/'outputs/best_model.pt',map_location='cpu',weights_only=True)['model_state'])
    device='cuda' if torch.cuda.is_available() else 'cpu';core.to(device).eval()
    before=[];after=[];targets=[]
    with torch.no_grad():
        for i,batch in enumerate(DataLoader(val,batch_size=16,shuffle=False)):
            batch=batch.to(device);original=core(batch)
            if i==0:assert torch.allclose(original,forward(core,batch,False),atol=1e-5,rtol=1e-5)
            before.append(original.softmax(1).cpu());after.append(forward(core,batch,True).softmax(1).cpu());targets.append(batch['patient'].y.cpu())
    before=torch.cat(before);after=torch.cat(after);targets=torch.cat(targets)
    with (SCALE/'outputs/validation_predictions.jsonl').open() as f:saved=[json.loads(x) for x in f]
    assert torch.allclose(before,torch.tensor([x['scores'] for x in saved]),atol=2e-5,rtol=2e-4)
    old=before.argmax(1);new=after.argmax(1);rows=[]
    for i in range(len(val)):
        r=val.record(i);p=saved[i];assert r['id']==p['id']
        counts=collections.Counter(t.split('_@_')[0] for t in r['tokens']);n=len(r['tokens']);q=len(counts);largest=max(counts,key=counts.get)
        rows.append({'id':r['id'],'target':r['target'],'baseline_prediction':enc.classes[old[i]],'diagnostic_prediction':enc.classes[new[i]],'token_n':n,'question_n':q,'largest_group':largest,'largest_group_answers':counts[largest],'largest_group_direct_mean_share':counts[largest]/n,'equal_question_direct_share':1/q,'E55_answers':counts.get('E_55',0),'E55_direct_mean_share':counts.get('E_55',0)/n})
    save(out/'question_weighting_records.json',rows)
    stats={}
    for name,subset in [('baseline_errors',[r for r in rows if r['target']!=r['baseline_prediction']]),('baseline_correct',[r for r in rows if r['target']==r['baseline_prediction']])]:
        stats[name]={'n':len(subset),'mean_E55_direct_share':sum(r['E55_direct_mean_share'] for r in subset)/len(subset),'mean_largest_group_share':sum(r['largest_group_direct_mean_share'] for r in subset)/len(subset),'max_largest_group_share':max(r['largest_group_direct_mean_share'] for r in subset)}
    result={'diagnostic':'frozen checkpoint; equal question weight only in observation->patient aggregation in all 3 layers','training_performed':False,'test_accessed':False,'baseline_reproduced':True,'uniform_manual_aggregation_matches_SAGEConv':True,'baseline':metrics(before,targets),'frozen_question_balanced':metrics(after,targets),'old_errors_fixed':int(((old!=targets)&(new==targets)).sum()),'old_correct_now_wrong':int(((old==targets)&(new!=targets)).sum()),'stats':stats,'seconds':time.perf_counter()-start,'caution':'Changes aggregation under fixed weights. Distribution shift; does not estimate performance after training. Direct mean shares are structural coefficients, not explanation/feature importance.'}
    save(out/'question_weighting_summary.json',result);print(json.dumps(result),flush=True)
if __name__=='__main__':main()
