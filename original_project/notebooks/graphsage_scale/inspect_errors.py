"""Read-only audit of saved model errors; writes only a new analysis directory."""
from pathlib import Path
import ast,csv,io,json,sqlite3,zipfile,collections,hashlib,sys
import torch
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent/'graphsage_pilot'))
from train_pilot import Encoder,KGGraphSAGE,read,save
from torch_geometric.loader import DataLoader
RAW=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\data\raw')
OUT=BASE/'analysis/error_review_37'

def main():
    OUT.mkdir(exist_ok=True);torch.set_num_threads(4)
    enc=Encoder(BASE/'data');classes=enc.classes
    with (BASE/'outputs/validation_predictions.jsonl').open() as f:preds=[json.loads(s) for s in f]
    errors=[p for p in preds if p['target']!=p['top5'][0]];assert len(errors)==37
    with sqlite3.connect(f'file:{(BASE/"data/patients.sqlite").as_posix()}?mode=ro',uri=True) as c:
        val={x['id']:x for (r,) in c.execute("SELECT record FROM patients WHERE split='validate'") for x in [json.loads(r)]}
        train=[json.loads(r) for (r,) in c.execute("SELECT record FROM patients t WHERE t.split='train' AND NOT EXISTS(SELECT 1 FROM patients v WHERE v.split='validate' AND v.signature=t.signature)")]
    needed={int(p['id'].split(':')[1]) for p in errors};raw={}
    with zipfile.ZipFile(RAW/'release_validate_patients.zip') as z:
        with z.open('release_validate_patients') as f:
            reader=csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'));columns=reader.fieldnames
            for i,row in enumerate(reader):
                if i in needed:raw[f'validate:{i}']=row
    assert len(raw)==37
    model=KGGraphSAGE(enc,enc.graph(val[errors[0]['id']]).edge_types)
    checkpoint=torch.load(BASE/'outputs/best_model.pt',map_location='cpu',weights_only=True)
    model.load_state_dict(checkpoint['model_state']);model.eval()
    def decode(t):
        parts=t.split('_@_',1);e=parts[0];v=parts[1] if len(parts)>1 else '1';m=enc.e[e]
        return {'token':t,'evidence':e,'question':m['question_en'],'value':v,'answer':m['value_meaning'].get(v,{}).get('en','Yes' if m['data_type']=='B' else v),'default':str(m['default_value'])==v,'history':m['is_antecedent']}
    groups=collections.defaultdict(list);details=[]
    for p in errors:
        x=val[p['id']];r=raw[x['id']]
        assert x['tokens']==ast.literal_eval(r['EVIDENCES']) and x['target']==r['PATHOLOGY'] and x['age']==int(r['AGE']) and x['sex']==r['SEX']
        true=x['target'];pred=p['top5'][0];ti=classes.index(true);pi=classes.index(pred)
        graph=enc.graph(x)
        assert graph['observation'].num_nodes==len(x['tokens'])
        assert graph['observation'].node_id.tolist()==[enc.tid[t] for t in x['tokens']]
        assert graph['observation'].evidence_id.tolist()==[enc.eid[t.split('_@_')[0]] for t in x['tokens']]
        assert graph['observation'].x[:,0].tolist()==[float(decode(t)['default']) for t in x['tokens']]
        with torch.no_grad():
            original=model(graph)[0];probs=original.softmax(0)
        assert torch.allclose(probs,torch.tensor(p['scores']),atol=2e-5,rtol=2e-4)
        # Remove one whole evidence question and its answers; synthetic input perturbation only.
        codes=sorted({t.split('_@_')[0] for t in x['tokens']});variants=[]
        for code in codes:
            reduced=dict(x,tokens=[t for t in x['tokens'] if t.split('_@_')[0]!=code])
            assert reduced['tokens'];variants.append(enc.graph(reduced))
        changed=[]
        with torch.no_grad():
            for batch in DataLoader(variants,batch_size=16,shuffle=False):changed.extend(model(batch).tolist())
        margin=float(original[pi]-original[ti]);sensitivity=[]
        for code,s in zip(codes,changed):
            new_margin=s[pi]-s[ti];winner=classes[max(range(49),key=lambda j:s[j])]
            sensitivity.append({'evidence':code,'question':enc.e[code]['question_en'],'original_pred_minus_true_logit':margin,'removed_pred_minus_true_logit':new_margin,'margin_drop':margin-new_margin,'winner_after_removal':winner})
        sensitivity.sort(key=lambda a:abs(a['margin_drop']),reverse=True)
        dd=ast.literal_eval(r['DIFFERENTIAL_DIAGNOSIS']);ddmap=dict(dd)
        xt=set(x['tokens']);nearest={}
        for disease in [true,pred]:
            best=[]
            for tr in train:
                if tr['target']!=disease:continue
                tt=set(tr['tokens']);j=len(xt&tt)/len(xt|tt)
                best.append((j,-abs(x['age']-tr['age']),tr['id'],tr))
            best.sort(key=lambda a:a[:3],reverse=True)
            nearest[disease]=[{'id':tr['id'],'token_jaccard':j,'age':tr['age'],'sex':tr['sex'],'only_patient':sorted(xt-set(tr['tokens'])),'only_neighbor':sorted(set(tr['tokens'])-xt)} for j,_,_,tr in best[:1]]
        d={'id':x['id'],'age':x['age'],'sex':x['sex'],'target':true,'predicted':pred,'true_rank':sorted(range(49),key=lambda j:p['scores'][j],reverse=True).index(ti)+1,'top5':[{'disease':a,'score':p['scores'][classes.index(a)]} for a in p['top5']], 'predicted_minus_true_score':p['scores'][pi]-p['scores'][ti], 'observations':[decode(t) for t in x['tokens']], 'source_initial_evidence':r.get('INITIAL_EVIDENCE'),'source_differential':dd,'predicted_in_source_differential':pred in ddmap,'source_differential_true_weight':ddmap.get(true),'source_differential_predicted_weight':ddmap.get(pred),'input_matches_original_source':True,'all_tokens_encoded':True,'sensitivity':sensitivity,'nearest_training_by_token_jaccard':nearest}
        details.append(d);groups[(true,pred)].append(d)
    summary=[]
    for (true,pred),cases in groups.items():
        a=set(enc.c[true]['symptoms'])|set(enc.c[true]['antecedents']);b=set(enc.c[pred]['symptoms'])|set(enc.c[pred]['antecedents'])
        cohorts={'errors':[val[d['id']] for d in cases], 'correct_true':[val[p['id']] for p in preds if p['target']==true and p['top5'][0]==true], 'correct_predicted_class':[val[p['id']] for p in preds if p['target']==pred and p['top5'][0]==pred]}
        candidate_codes=sorted(a^b)
        rates=[]
        for code in candidate_codes:
            row={'code':code,'question':enc.e[code]['question_en'],'linked_only_to':true if code in a else pred}
            for name,cohort in cohorts.items():
                present=sum(any(t.split('_@_')[0]==code for t in r['tokens']) for r in cohort)
                nondefault=sum(any(t.split('_@_')[0]==code and not decode(t)['default'] for t in r['tokens']) for r in cohort)
                row[name]={'n':len(cohort),'recorded':present,'nondefault':nondefault}
            rates.append(row)
        summary.append({'true':true,'predicted':pred,'n':len(cases),'shared_metadata_codes':len(a&b),'only_true_metadata':sorted(a-b),'only_pred_metadata':sorted(b-a),'differential_contains_predicted':sum(d['predicted_in_source_differential'] for d in cases),'true_ranks':dict(collections.Counter(d['true_rank'] for d in cases)),'metadata_difference_rates':rates})
    save(OUT/'cases_37.json',details);save(OUT/'group_summary.json',summary)
    save(OUT/'checks.json',{'original_source_records_matched':37,'all_observation_tokens_encoded':37,'saved_predictions_reproduced_on_cpu':37,'checkpoint_epoch':checkpoint['epoch'],'test_accessed':False,'source_columns':columns,'true_rank_counts':dict(collections.Counter(d['true_rank'] for d in details)),'predicted_in_source_differential':sum(d['predicted_in_source_differential'] for d in details),'note':'Evidence removal is synthetic sensitivity analysis, not clinical or causal explanation. No retraining.'})
    save(OUT/'provenance.json',{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [BASE/'inspect_errors.py',BASE/'outputs/best_model.pt',BASE/'outputs/validation_predictions.jsonl',BASE/'data/release_evidences.json',BASE/'data/release_conditions.json']})
    print(json.dumps(read(OUT/'checks.json'),ensure_ascii=False));print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
