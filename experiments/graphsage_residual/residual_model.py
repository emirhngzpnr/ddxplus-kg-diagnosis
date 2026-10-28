"""Experimental residual GraphSAGE. Same graph, width, layers and classifier."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks/graphsage_pilot'))
from train_pilot import KGGraphSAGE as OriginalGraphSAGE
import torch.nn.functional as F

class KGGraphSAGE(OriginalGraphSAGE):
    def forward(self,g):
        x={'patient':self.patient_project(g['patient'].x),
           'evidence':self.evidence_embedding(g['evidence'].node_id)+self.evidence_project(g['evidence'].x),
           'disease':self.disease_embedding(g['disease'].node_id),
           'observation':self.value_embedding(g['observation'].node_id)+self.evidence_embedding(g['observation'].evidence_id)+self.observation_project(g['observation'].x)}
        for layer in self.layers:
            messages=layer(x,g.edge_index_dict)
            x={k:F.dropout(F.relu((v+x[k])*0.5),p=self.dropout,training=self.training) for k,v in messages.items()}
        return self.output(x['patient'])
