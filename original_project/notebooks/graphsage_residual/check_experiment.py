"""Small functional checks, not a performance experiment."""
from pathlib import Path
import hashlib,json,torch
from train_residual import Encoder,KGGraphSAGE,Patients,DATA,run,ROOT
from train_pilot import KGGraphSAGE as Original
from torch_geometric.loader import DataLoader
torch.set_num_threads(2);torch.manual_seed(42)
enc=Encoder(DATA);ds=Patients(DATA/'patients.sqlite','train',enc,32)
batch=next(iter(DataLoader(ds,batch_size=4)));model=KGGraphSAGE(enc,batch.edge_types)
assert sum(p.numel() for p in model.parameters())==sum(p.numel() for p in Original(enc,batch.edge_types).parameters())
model.eval();scores=model(batch);assert scores.shape==(4,49) and torch.isfinite(scores).all()
changed=batch.clone();changed['patient'].y=(changed['patient'].y+1)%49
assert torch.equal(scores,model(changed)), 'Labels affected forward pass'
scores.sum().backward();assert model.disease_embedding.weight.grad.abs().sum()>0
p=ROOT/'graphsage_full/outputs/best_model.pt';before=hashlib.sha256(p.read_bytes()).hexdigest()
out=Path(__file__).resolve().parent/'smoke_outputs'
assert not out.exists(),'Use a fresh smoke directory, do not overwrite an earlier check.'
run(DATA,out,device='cpu',limit=32,max_epochs=1,save_every=2)
assert before==hashlib.sha256(p.read_bytes()).hexdigest()
r={'finite_output':True,'target_independent_forward':True,'disease_to_patient_gradient':True,'same_parameter_count':True,'tiny_train_validation_completed':True,'original_checkpoint_unchanged':True,'original_checkpoint_sha256':before,'test_accessed':False,'note':'32 training / 32 validation records, one epoch. Functional check only, not evidence of model quality.'}
(Path(__file__).resolve().parent/'check_result.json').write_text(json.dumps(r,indent=2),encoding='utf-8');print(json.dumps(r))
