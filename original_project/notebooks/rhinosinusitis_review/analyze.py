"""Analyze acute/chronic cohorts using completed GraphSAGE; no test access or training."""
from pathlib import Path
import json,sqlite3,sys,collections,hashlib
import torch
from torch_geometric.loader import DataLoader
BASE=Path(__file__).resolve().parent
FULL=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full')
sys.path.insert(0,str(FULL.parent/'graphsage_pilot'))
from train_pilot import Encoder,KGGraphSAGE,read,save
A='Acute rhinosinusitis';C='Chronic rhinosinusitis'
def signature(r,age=True):return json.dumps(([r['age'],r['sex']] if age else [])+[sorted(r['tokens'])])
def main():
    out=BASE/'outputs';out.mkdir(exist_ok=True);torch.set_num_threads(4)
    cohorts={'train':[],'validate':[]}
    with sqlite3.connect(f'file:{(FULL/"data/patients.sqlite").as_posix()}?mode=ro',uri=True) as db:
        for split,raw in db.execute("SELECT split,record FROM patients WHERE json_extract(record,'$.target') IN (?,?)",(A,C)):
            r=json.loads(raw);r['hard']=not any(t.split('_@_')[0] in ('E_91','E_209') for t in r['tokens']);cohorts[split].append(r)
    enc=Encoder(FULL/'data');model=KGGraphSAGE(enc,enc.graph(cohorts['validate'][0]).edge_types)
    model.load_state_dict(torch.load(FULL/'outputs/best_model.pt',map_location='cpu',weights_only=True)['model_state'])
    device='cuda' if torch.cuda.is_available() else 'cpu';model.to(device).eval()
    class Lazy(torch.utils.data.Dataset):
        def __len__(self):return len(cohorts['validate'])
        def __getitem__(self,i):return enc.labeled(cohorts['validate'][i])
    scores=[]
    with torch.no_grad():
        for g in DataLoader(Lazy(),batch_size=16,shuffle=False):scores.extend(model(g.to(device)).softmax(1).cpu().tolist())
    records=[]
    for r,s in zip(cohorts['validate'],scores):
        rank=sorted(range(49),key=lambda j:s[j],reverse=True);pred=enc.classes[rank[0]]
        records.append({**r,'prediction':pred,'correct':pred==r['target'],'true_rank':rank.index(enc.classes.index(r['target']))+1,'top3':[{'disease':enc.classes[j],'score':s[j]} for j in rank[:3]]})
    expected=read(FULL/'outputs/best_validation.json');cm=expected['confusion_matrix']
    for disease in [A,C]:
        actual=collections.Counter(r['prediction'] for r in records if r['target']==disease)
        for j,cls in enumerate(enc.classes):assert actual[cls]==cm[enc.classes.index(disease)][j]
    summary={'test_accessed':False,'training_performed':False,'cohort_predictions_match_full_saved_confusion':True,'groups':{},'questions':{k:enc.e[k]['question_en'] for k in ['E_91','E_209','E_55','E_56','E_58','E_59']}}
    for split,rows in [('train',cohorts['train']),('validate',records)]:
        for disease in [A,C]:
            for hard in [False,True]:
                sub=[r for r in rows if r['target']==disease and r['hard']==hard]
                key=f'{split}|{disease}|'+('no_E91_E209' if hard else 'E91_or_E209_recorded')
                summary['groups'][key]={'n':len(sub),'mean_age':sum(r['age'] for r in sub)/len(sub) if sub else None,'female_n':sum(r['sex']=='F' for r in sub)}
                if split=='validate':summary['groups'][key].update(correct=sum(r['correct'] for r in sub),wrong=sum(not r['correct'] for r in sub))
    wrong=[r for r in records if r['target']==A and not r['correct']];assert len(wrong)==338
    save(out/'validation_pair_records.json',records)
    save(out/'acute_errors_338.json',wrong)
    # Input overlap ignoring demographics is descriptive; these labels are not changed.
    sets={d:{signature(r,False) for r in cohorts['train'] if r['target']==d} for d in [A,C]}
    summary['training_cross_label_identical_token_sets']=len(sets[A]&sets[C])
    # Frequencies for nondefault question-value tokens, all values retained in separate rows.
    groups={'train_acute_hard':[r for r in cohorts['train'] if r['target']==A and r['hard']], 'train_chronic':[r for r in cohorts['train'] if r['target']==C], 'validation_acute_wrong':wrong,'validation_acute_correct_hard':[r for r in records if r['target']==A and r['hard'] and r['correct']],'validation_chronic':[r for r in records if r['target']==C]}
    counts={k:collections.Counter(t for r in rows for t in set(r['tokens'])) for k,rows in groups.items()}
    features=[]
    for token in sorted(set(counts['train_acute_hard'])|set(counts['train_chronic'])):
        code,*value=token.split('_@_',1);m=enc.e[code];v=value[0] if value else '1'
        f={'token':token,'question':m['question_en'],'answer':m['value_meaning'].get(v,{}).get('en','Yes' if m['data_type']=='B' else v),'default':str(m['default_value'])==v}
        for key,rows in groups.items():f[key]={'count':counts[key][token],'n':len(rows),'rate':counts[key][token]/len(rows) if rows else 0}
        f['training_rate_difference']=f['train_acute_hard']['rate']-f['train_chronic']['rate'];features.append(f)
    features.sort(key=lambda f:abs(f['training_rate_difference']),reverse=True);save(out/'token_comparison.json',features)
    # Age and question-size descriptives; no claim these are causal attributions.
    desc={}
    for key,rows in groups.items():
        ages=sorted(r['age'] for r in rows);dist=collections.Counter()
        n_answers=[]
        for r in rows:
            dist[str((r['age']//10)*10)]+=1;n_answers.append(sum(t.startswith('E_55_@_') for t in r['tokens']))
        desc[key]={'n':len(rows),'age_decades':dict(sorted(dist.items(),key=lambda p:int(p[0]))),'age_mean':sum(ages)/len(ages),'E55_answer_count_mean':sum(n_answers)/len(n_answers)}
    save(out/'descriptives.json',desc);save(out/'summary.json',summary)
    hard_n=sum(r['hard'] for r in cohorts['train'] if r['target']==A);acute_n=sum(r['target']==A for r in cohorts['train'])
    # Single candidate: upweight difficult acute training examples, preserve mean acute class weight.
    multiplier=2.;easy_weight=(acute_n-multiplier*hard_n)/(acute_n-hard_n)
    assert 0<easy_weight<1
    save(out/'candidate_loss_weights.json',{'definition':'Acute target AND neither E_91 nor E_209 in recorded evidence','training_acute_n':acute_n,'training_acute_hard_n':hard_n,'hard_acute_weight':multiplier,'other_acute_weight':easy_weight,'all_other_diseases_weight':1.,'training_mean_acute_weight':(hard_n*multiplier+(acute_n-hard_n)*easy_weight)/acute_n,'validation_labels_not_used_to_compute_weights':True,'status':'proposal only; no retraining performed'})
    with (FULL/'outputs/best_model.pt').open('rb') as f:checkpoint_hash=hashlib.file_digest(f,'sha256').hexdigest()
    save(out/'provenance.json',{'checkpoint_sha256':checkpoint_hash,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'source_ready':read(FULL/'data/ready.json')})
    print(json.dumps(summary,ensure_ascii=False));print(json.dumps(read(out/'candidate_loss_weights.json')));print(json.dumps(features[:6],ensure_ascii=False))
if __name__=='__main__':main()
