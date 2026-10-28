"""Functional controls for all readouts, including graph batching invariance."""
from common import *
from models import *
import torch
from torch_geometric.data import Batch
def main():
 torch.set_num_threads(2);enc=Encoder(ROOT/'graphsage_full/data');rows=read(BASE/'data/fit.json')[:3];graphs=[enc.labeled(r) for r in rows];batch=Batch.from_data_list(graphs)
 results={}
 for v in VARIANTS:
  torch.manual_seed(42);m=ReadoutGraphSAGE(enc,graphs[0].edge_types,v);m.eval();s=m(batch)
  assert s.shape==(3,49) and torch.isfinite(s).all()
  singles=torch.cat([m(g) for g in graphs]);assert torch.allclose(s,singles,atol=2e-5,rtol=1e-4),'Cross-patient pooling: '+v
  modified=batch.clone();modified['patient'].y=(modified['patient'].y+1)%49;assert torch.equal(s,m(modified))
  s.square().sum().backward();assert m.disease_embedding.weight.grad.abs().sum()>0
  torch.manual_seed(42);original=Original(enc,graphs[0].edge_types);original.eval()
  for k,t in original.state_dict().items():
   if not k.startswith('output.'):assert torch.equal(t,m.state_dict()[k]),'Encoder initialization differs'
  if v=='baseline':assert torch.equal(s,original(batch))
  results[v]={'parameters':sum(p.numel() for p in m.parameters()),'single_vs_batch_match':True,'labels_not_used_in_forward':True,'disease_gradient_positive':True,'same_initial_encoder_weights':True}
 save(BASE/'checks.json',results);print(json.dumps(results,indent=2))
if __name__=='__main__':main()
