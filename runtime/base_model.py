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

