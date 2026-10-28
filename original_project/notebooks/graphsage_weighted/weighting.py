"""Training-loss weights only. Target labels never enter model features."""
from pathlib import Path
import json,torch
WEIGHTS=json.loads((Path(__file__).resolve().parent/'loss_weights.json').read_text(encoding='utf-8'))
def sample_weights(batch,encoder):
    y=batch['patient'].y
    src,dst=batch['observation','rev_recorded','patient'].edge_index
    code=batch['observation'].evidence_id[src]
    indicators=(code==encoder.eid['E_91'])|(code==encoder.eid['E_209'])
    present=torch.zeros(len(y),device=y.device).index_add_(0,dst,indicators.float())>0
    acute=y==encoder.classes.index('Acute rhinosinusitis')
    weights=torch.ones(len(y),device=y.device)
    weights[acute & present]=WEIGHTS['other_acute_weight']
    weights[acute & ~present]=WEIGHTS['hard_acute_weight']
    return weights
