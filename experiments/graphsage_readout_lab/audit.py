"""Audit actual fit graphs and find similar cross-label fit pairs; no diagnosis rules."""
from common import *
import torch, numpy as np
from torch_geometric.data import Batch
def main():
 torch.set_num_threads(2);out=BASE/'audit';out.mkdir(exist_ok=True)
 rows=read(BASE/'data/fit.json');pair=[r for r in rows if r['target'] in [A,C]]
 enc=Encoder(ROOT/'graphsage_full/data');unique=set(read(BASE/'data/manifest.json')['fit_unique_pair_tokens'])
 count=0;default_n=0;max_multi=0
 for r in pair:
  g=enc.graph(r);assert 'y' not in g['patient'];assert len(r['tokens'])==g['observation'].num_nodes
  assert [enc.tokens[i] for i in g['observation'].node_id.tolist()]==r['tokens']
  n=len(r['tokens']);assert g['patient','recorded','observation'].edge_index.shape==(2,n)
  assert torch.equal(g['observation','of','evidence'].edge_index[1],g['observation'].evidence_id)
  assert torch.equal(g['observation','rev_recorded','patient'].edge_index,g['patient','recorded','observation'].edge_index.flip(0))
  group={}
  for j,t in enumerate(r['tokens']):
   code,*v=t.split('_@_',1);val=v[0] if v else '1';m=enc.e[code];f=g['observation'].x[j];group[code]=group.get(code,0)+1
   assert f[0].item()==float(str(m['default_value'])==val);assert f[1].item()==float(m['is_antecedent']);default_n+=int(f[0])
   if m['data_type']!='B' and not val.startswith('V_'):
    values=list(map(float,m['possible-values']));expected=(float(val)-min(values))/max(max(values)-min(values),1.)
    assert abs(f[2].item()-expected)<1e-6 and f[3].item()==1
  max_multi=max(max_multi,max(group.values()));count+=1
 # Find nearest opposite-label patients by recorded-token Jaccard only.
 aa=[r for r in pair if r['target']==A and not unique.intersection(r['tokens'])]
 cc=[r for r in pair if r['target']==C and not unique.intersection(r['tokens'])]
 def matrix(rr):
  result=torch.zeros((len(rr),len(enc.tokens)),dtype=torch.float32)
  for i,r in enumerate(rr):result[i,list({enc.tid[t] for t in r['tokens']})]=1
  return result
 am=matrix(aa);cm=matrix(cc);an=am.sum(1).numpy();cn=cm.sum(1).numpy();matches=[]
 for start in range(0,len(aa),128):
  inter=(am[start:start+128]@cm.T).numpy();jac=inter/(an[start:start+128,None]+cn[None,:]-inter)
  ix=jac.argmax(1)
  for j,k in enumerate(ix):
   a=aa[start+j];c=cc[int(k)];matches.append({'acute':a,'chronic':c,'jaccard':float(jac[j,k]),'acute_only':sorted(set(a['tokens'])-set(c['tokens'])),'chronic_only':sorted(set(c['tokens'])-set(a['tokens']))})
 matches.sort(key=lambda r:r['jaccard'],reverse=True);save(out/'nearest_pairs.json',matches[:30])
 summary={'fit_pair_graphs_audited':count,'token_roundtrip':True,'observations_retained':True,'numeric_and_default_flags_match_metadata':True,'recorded_and_of_edges_checked':True,'retained_default_observations':default_n,'max_answers_per_question':max_multi,'hard_fit_acute':len(aa),'hard_fit_chronic':len(cc),'nearest_cross_label_jaccard_mean':float(np.mean([r['jaccard'] for r in matches])),'nearest_cross_label_jaccard_max':matches[0]['jaccard'],'identical_token_sets':sum(r['jaccard']==1 for r in matches),'note':'Fit only; token similarity ignores age/sex. No clinical rule or explanation of model decisions. Does not prove absence of every possible encoding issue.'}
 save(out/'summary.json',summary);print(json.dumps(summary,indent=2))
 lines=['# Eğitim içindeki benzer akut/kronik çiftler','','Benzerlik yalnız kayıtlı token kümelerine dayanır; yaş ve cinsiyet ayrıca gösterilir. Kayıtlı olmayan cevap kesin yokluk değildir.','']
 for r in matches[:20]:
  a=r['acute'];c=r['chronic'];lines += [f"## {a['id']} / {c['id']}",'',f"Akut: yaş {a['age']}, {a['sex']}. Kronik: yaş {c['age']}, {c['sex']}. Jaccard: {r['jaccard']:.3f}.",'']
  for label,key in [('Yalnız akut kayıtta','acute_only'),('Yalnız kronik kayıtta','chronic_only')]:
   lines += ['**'+label+'**','']
   for t in r[key]:
    code,*v=t.split('_@_',1);val=v[0] if v else '1';m=enc.e[code];answer=m['value_meaning'].get(val,{}).get('en','Yes' if m['data_type']=='B' else val)
    lines += [f"- {t}: {m['question_en']} = {answer}"]
   if not r[key]:lines+=['Farklı token yok.']
   lines+=['']
 (out/'HASTA_CIFTLERI.md').write_text('\n'.join(lines),encoding='utf-8')
if __name__=='__main__':main()
