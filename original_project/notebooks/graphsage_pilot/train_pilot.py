"""Üç katmanlı ilişki bazlı GraphSAGE: küçük çalışma doğrulaması."""
from pathlib import Path
import json, random, time, platform, hashlib
import torch
from torch import nn
import torch.nn.functional as F
import torch_geometric
from torch_geometric.data import HeteroData
from torch_geometric.loader import DataLoader
from torch_geometric.nn import HeteroConv, SAGEConv

BASE=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')

class Encoder:
    def __init__(self,folder):
        self.e=read(folder/'release_evidences.json');self.c=read(folder/'release_conditions.json')
        self.classes=read(folder/'classes.json');self.codes=sorted(self.e)
        self.eid={e:i for i,e in enumerate(self.codes)}
        self.tokens=[]
        for e in self.codes:
            m=self.e[e]
            self.tokens.extend([e] if m['data_type']=='B' else [f'{e}_@_{v}' for v in m['possible-values']])
        self.tid={t:i for i,t in enumerate(self.tokens)}
        assert len(self.tid)==len(self.tokens)
        self.static={}
        for field,rel in [('symptoms','symptom_link'),('antecedents','history_link')]:
            edges=[(i,self.eid[e]) for i,d in enumerate(self.classes) for e in self.c[d][field]]
            edge=torch.tensor(edges,dtype=torch.long).t().contiguous()
            self.static[('disease',rel,'evidence')]=edge
            self.static[('evidence','rev_'+rel,'disease')]=edge.flip(0)
        edges=[(self.eid[e],self.eid[m['code_question']]) for e,m in self.e.items()
               if m['code_question'] in self.eid and m['code_question']!=e]
        edge=torch.tensor(edges,dtype=torch.long).t().contiguous()
        self.static[('evidence','detail_of','evidence')]=edge
        self.static[('evidence','rev_detail_of','evidence')]=edge.flip(0)
    def graph(self,x):
        # 'target' bu fonksiyonda okunmaz.
        g=HeteroData();n=len(x['tokens'])
        g['patient'].x=torch.tensor([[x['age']/100.,float(x['sex']=='M'),float(x['sex']=='F')]])
        g['patient'].num_nodes=1
        g['disease'].node_id=torch.arange(len(self.classes));g['disease'].num_nodes=len(self.classes)
        g['evidence'].node_id=torch.arange(len(self.codes));g['evidence'].num_nodes=len(self.codes)
        g['evidence'].x=torch.tensor([[float(self.e[e]['is_antecedent'])] for e in self.codes])
        eids=[];tids=[];features=[]
        for t in x['tokens']:
            parts=t.split('_@_',1);e=parts[0];m=self.e[e];value=parts[1] if len(parts)==2 else '1'
            eids.append(self.eid[e]);tids.append(self.tid[t])
            default=float(str(m['default_value'])==value)
            numeric=0.;is_numeric=0.
            if m['data_type']!='B' and not value.startswith('V_'):
                vals=[float(v) for v in m['possible-values']]
                numeric=(float(value)-min(vals))/max(max(vals)-min(vals),1.)
                is_numeric=1.
            features.append([default,float(m['is_antecedent']),numeric,is_numeric])
        g['observation'].node_id=torch.tensor(tids);g['observation'].evidence_id=torch.tensor(eids)
        g['observation'].x=torch.tensor(features);g['observation'].num_nodes=n
        for key,edge in self.static.items():g[key].edge_index=edge.clone()
        edge=torch.stack([torch.arange(n),torch.tensor(eids)])
        g['observation','of','evidence'].edge_index=edge
        g['evidence','rev_of','observation'].edge_index=edge.flip(0)
        edge=torch.stack([torch.zeros(n,dtype=torch.long),torch.arange(n)])
        g['patient','recorded','observation'].edge_index=edge
        g['observation','rev_recorded','patient'].edge_index=edge.flip(0)
        return g
    def labeled(self,x):
        g=self.graph(x);g['patient'].y=torch.tensor([self.classes.index(x['target'])]);return g

class KGGraphSAGE(nn.Module):
    def __init__(self,encoder,edge_types,hidden=64,layers=3,dropout=.1):
        super().__init__();self.dropout=dropout
        self.evidence_embedding=nn.Embedding(len(encoder.codes),hidden)
        self.value_embedding=nn.Embedding(len(encoder.tokens),hidden)
        self.disease_embedding=nn.Embedding(len(encoder.classes),hidden)
        self.patient_project=nn.Linear(3,hidden)
        self.observation_project=nn.Linear(4,hidden)
        self.evidence_project=nn.Linear(1,hidden)
        self.layers=nn.ModuleList([HeteroConv({key:SAGEConv((hidden,hidden),hidden,aggr='mean') for key in edge_types},aggr='mean') for _ in range(layers)])
        self.output=nn.Linear(hidden,len(encoder.classes))
    def forward(self,g):
        x={'patient':self.patient_project(g['patient'].x),
           'evidence':self.evidence_embedding(g['evidence'].node_id)+self.evidence_project(g['evidence'].x),
           'disease':self.disease_embedding(g['disease'].node_id),
           'observation':self.value_embedding(g['observation'].node_id)+self.evidence_embedding(g['observation'].evidence_id)+self.observation_project(g['observation'].x)}
        for layer in self.layers:
            x={k:F.dropout(F.relu(v),p=self.dropout,training=self.training) for k,v in layer(x,g.edge_index_dict).items()}
        return self.output(x['patient'])

@torch.no_grad()
def evaluate(model,loader,device):
    model.eval();total=loss=top1=top3=top5=0;cm=torch.zeros(49,49,dtype=torch.long);all_scores=[]
    for batch in loader:
        batch=batch.to(device);scores=model(batch);y=batch['patient'].y;n=y.numel()
        loss+=F.cross_entropy(scores,y,reduction='sum').item();total+=n
        ranking=scores.topk(5,dim=1).indices
        top1+=(ranking[:,0]==y).sum().item();top3+=(ranking[:,:3]==y[:,None]).any(1).sum().item();top5+=(ranking==y[:,None]).any(1).sum().item()
        for a,b in zip(y.cpu(),ranking[:,0].cpu()):cm[a,b]+=1
        all_scores.extend(scores.softmax(1).cpu().tolist())
    tp=cm.diag().float();f1=2*tp/(cm.sum(0)+cm.sum(1)).clamp(min=1)
    return {'loss':loss/total,'top1':top1/total,'top3':top3/total,'top5':top5/total,'macro_f1':f1.mean().item()},all_scores

def main():
    torch.set_num_threads(4);random.seed(42);torch.manual_seed(42)
    if torch.cuda.is_available():torch.cuda.manual_seed_all(42)
    device=torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    out=BASE/'outputs';out.mkdir(exist_ok=True)
    enc=Encoder(BASE/'data');train=read(BASE/'data/train.json');val=read(BASE/'data/validate.json')
    assert read(BASE/'data/sampling.json')['selected_input_overlap']==0
    config={'seed':42,'hidden':64,'layers':3,'batch_size':16,'epochs':5,'lr':.001,'dropout':.1,'weight_decay':1e-4,
            'train_n':len(train),'validation_n':len(val),'test_used':False,'sampling':'class balanced pilot',
            'numeric_scaling':'age/100; ordinal values scaled by metadata range',
            'initial_evidence_used':False,'default_observations':'retained with explicit default feature',
            'layer_aggregation':'mean within relations and mean across relations'}
    train_g=[enc.labeled(x) for x in train];val_g=[enc.labeled(x) for x in val]
    sample=enc.graph(train[0]);changed=dict(train[0],target='a different label')
    other=enc.graph(changed)
    for kind in sample.node_types:
        for key,v in sample[kind].items():
            if torch.is_tensor(v):assert torch.equal(v,other[kind][key])
    assert 'y' not in sample['patient']
    model=KGGraphSAGE(enc,sample.edge_types).to(device)
    probe=sample.clone().to(device);model.eval();logits=model(probe)
    assert logits.shape==(1,49) and torch.isfinite(logits).all()
    # Hastalık bilgisinden hasta çıktısına diferansiyellenebilir yol mevcut mu?
    logits.sum().backward()
    disease_grad=model.disease_embedding.weight.grad.abs().sum().item()
    assert disease_grad>0,'Hastalık bilgisi hasta çıktısına ulaşmıyor.'
    model.zero_grad(set_to_none=True)
    loaders={'train':DataLoader(train_g,batch_size=16,shuffle=True,num_workers=0,generator=torch.Generator().manual_seed(42)),
             'val':DataLoader(val_g,batch_size=16,shuffle=False,num_workers=0)}
    baseline,_=evaluate(model,loaders['val'],device)
    opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=1e-4)
    best=float('inf');history=[];start=time.perf_counter()
    if device.type=='cuda':torch.cuda.reset_peak_memory_stats()
    for epoch in range(1,6):
        model.train();running=count=0
        for batch in loaders['train']:
            batch=batch.to(device);opt.zero_grad(set_to_none=True);scores=model(batch)
            loss=F.cross_entropy(scores,batch['patient'].y);assert torch.isfinite(loss)
            loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5);opt.step()
            running+=loss.item()*batch['patient'].y.numel();count+=batch['patient'].y.numel()
        metrics,_=evaluate(model,loaders['val'],device)
        row={'epoch':epoch,'train_loss':running/count,**{'validation_'+k:v for k,v in metrics.items()}}
        history.append(row);print(json.dumps(row),flush=True)
        if metrics['loss']<best:
            best=metrics['loss'];best_epoch=epoch
            torch.save({'model_state':model.state_dict(),'config':config,'classes':enc.classes,
                        'evidence_codes':enc.codes,'value_tokens':enc.tokens,'epoch':epoch},out/'best_model.pt')
    checkpoint=torch.load(out/'best_model.pt',map_location=device,weights_only=True)
    model.load_state_dict(checkpoint['model_state']);metrics,scores=evaluate(model,loaders['val'],device)
    save(out/'validation_predictions.json',[{'id':x['id'],'target':x['target'],'scores':s,
         'top5':[enc.classes[j] for j in sorted(range(49),key=lambda j:s[j],reverse=True)[:5]]} for x,s in zip(val,scores)])
    environment={'python':platform.python_version(),'torch':torch.__version__,'pyg':torch_geometric.__version__,
                 'cuda_runtime':torch.version.cuda,'device':str(device),
                 'gpu':torch.cuda.get_device_name() if device.type=='cuda' else None}
    results={'config':config,'environment':environment,'parameters':sum(p.numel() for p in model.parameters()),
             'before_training':baseline,'history':history,'best_epoch':best_epoch,'best_validation':metrics,
             'training_seconds':time.perf_counter()-start,
             'peak_allocated_vram_mib':torch.cuda.max_memory_allocated()/2**20 if device.type=='cuda' else 0,
             'checks':{'output_shape':[1,49],'target_independent_graph':True,'disease_embedding_gradient_sum':disease_grad},
             'note':'Only balanced pilot validation. No full-dataset or test-performance claim.'}
    save(out/'results.json',results);save(out/'config.json',config)
    provenance={str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest()
                for p in list((BASE/'data').glob('*.json'))+[BASE/'train_pilot.py']}
    save(out/'input_sha256.json',provenance)
    save(out/'feature_schema.json',{'classes':enc.classes,'evidence_codes':enc.codes,'value_tokens':enc.tokens,
                                   'relations':[list(x) for x in sample.edge_types]})
    print(json.dumps({'completed':True,'device':str(device),'best_validation':metrics,'seconds':results['training_seconds']}),flush=True)
if __name__=='__main__':main()
