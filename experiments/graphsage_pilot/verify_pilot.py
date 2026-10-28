"""Eğitim çıktısını ve PyG batch kimliklerini bağımsız olarak kontrol eder."""
from pathlib import Path
import json
import torch
from torch_geometric.loader import DataLoader
from train_pilot import Encoder, KGGraphSAGE, read, save

base=Path(__file__).resolve().parent
enc=Encoder(base/'data')
records=read(base/'data/validate.json')
graphs=[enc.graph(x) for x in records[:2]]
changed=enc.graph(dict(records[0],target='changed'))
for relation in graphs[0].edge_types:
    assert torch.equal(graphs[0][relation].edge_index,changed[relation].edge_index)
batch=next(iter(DataLoader(graphs,batch_size=2)))
for kind in ['disease','evidence','observation']:
    assert torch.equal(batch[kind].node_id,torch.cat([g[kind].node_id for g in graphs]))
assert torch.equal(batch['observation'].evidence_id,torch.cat([g['observation'].evidence_id for g in graphs]))
checkpoint=torch.load(base/'outputs/best_model.pt',map_location='cpu',weights_only=True)
model=KGGraphSAGE(enc,graphs[0].edge_types)
model.load_state_dict(checkpoint['model_state']);model.eval()
with torch.no_grad():
    single=torch.cat([model(g) for g in graphs])
    batched=model(batch)
assert torch.allclose(single,batched,atol=1e-5,rtol=1e-5)
preds=read(base/'outputs/validation_predictions.json')
assert len(preds)==len(records)==392
correct=sum(p['top5'][0]==r['target'] for p,r in zip(preds,records))
assert all(p['id']==r['id'] and p['target']==r['target'] for p,r in zip(preds,records))
assert all(len(p['scores'])==49 and abs(sum(p['scores'])-1)<1e-5 for p in preds)
results=read(base/'outputs/results.json')
assert abs(correct/392-results['best_validation']['top1'])<1e-8
checks={'batch_ids_preserved':True,'batched_vs_single_predictions_match':True,
        'edges_target_independent':True,'predictions_match_validation_records':True,
        'correct_top1':correct,'incorrect_top1':392-correct}
save(base/'outputs/verification.json',checks)
print(json.dumps(checks))
