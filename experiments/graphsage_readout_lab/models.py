"""GraphSAGE readout ablations; identical graph and three message-passing layers."""
from common import *
import torch
from torch import nn
import torch.nn.functional as F
from torch_geometric.nn import global_mean_pool,global_max_pool
VARIANTS=['baseline','late_mean','late_meanmax','early_meanmax','question_mean']
class ReadoutGraphSAGE(Original):
 def __init__(self,encoder,edge_types,variant='baseline',hidden=64,layers=3,dropout=.1):
  super().__init__(encoder,edge_types,hidden,layers,dropout)
  assert variant in VARIANTS;self.variant=variant;self.evidence_count=len(encoder.codes)
  if variant!='baseline':
   # Common encoder initialization/RNG unaffected by the extra classifier.
   with torch.random.fork_rng(devices=[]):
    self.output=nn.Linear(hidden*(3 if variant.endswith('meanmax') else 2),len(encoder.classes))
 def forward(self,g):
  x={'patient':self.patient_project(g['patient'].x),'evidence':self.evidence_embedding(g['evidence'].node_id)+self.evidence_project(g['evidence'].x),'disease':self.disease_embedding(g['disease'].node_id),'observation':self.value_embedding(g['observation'].node_id)+self.evidence_embedding(g['observation'].evidence_id)+self.observation_project(g['observation'].x)}
  initial=x['observation']
  for layer in self.layers:x={k:F.dropout(F.relu(v),p=self.dropout,training=self.training) for k,v in layer(x,g.edge_index_dict).items()}
  if self.variant=='baseline':return self.output(x['patient'])
  n=x['patient'].shape[0];batch=g['observation'].batch if 'batch' in g['observation'] else torch.zeros(initial.shape[0],dtype=torch.long,device=initial.device)
  obs=initial if self.variant=='early_meanmax' else x['observation']
  if self.variant=='question_mean':
   ids=batch*self.evidence_count+g['observation'].evidence_id
   keys,inverse=torch.unique(ids,sorted=True,return_inverse=True)
   question=global_mean_pool(obs,inverse,size=len(keys))
   pooled=global_mean_pool(question,keys//self.evidence_count,size=n)
   combined=torch.cat([x['patient'],pooled],dim=1)
  else:
   parts=[x['patient'],global_mean_pool(obs,batch,size=n)]
   if self.variant.endswith('meanmax'):parts.append(global_max_pool(obs,batch,size=n))
   combined=torch.cat(parts,dim=1)
  return self.output(combined)
