"""Compare chosen checkpoints using predefined development-validation criteria."""
from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def per_class(v,name):
    i=v['classes'].index(name);cm=v['confusion_matrix'];tp=cm[i][i];n=sum(cm[i]);pred=sum(row[i] for row in cm)
    return {'n':n,'correct':tp,'recall':tp/n,'precision':tp/pred if pred else 0.,'f1':2*tp/(n+pred)}
def main():
    old=read(BASE/'baseline_validation.json');new=read(BASE/'outputs/best_validation.json')
    a='Acute rhinosinusitis';c='Chronic rhinosinusitis'
    before={x:per_class(old,x) for x in [a,c]};after={x:per_class(new,x) for x in [a,c]}
    checks={'acute_recall_gain_at_least_2_percentage_points':after[a]['recall']>=before[a]['recall']+.02,'chronic_recall_at_least_99_5_percent':after[c]['recall']>=.995,'acute_precision_at_least_99_5_percent':after[a]['precision']>=.995,'pair_mean_f1_improves':sum(after[x]['f1'] for x in [a,c])>sum(before[x]['f1'] for x in [a,c]),'overall_macro_f1_drop_at_most_0_001':new['metrics']['macro_f1']>=old['metrics']['macro_f1']-.001,'top3_at_least_99_99_percent':new['metrics']['top3']>=.9999}
    result={'before':before,'after':after,'criteria':checks,'all_criteria_passed':all(checks.values()),'note':'Exploratory development-validation comparison, not independent test or statistical significance proof. Original model not replaced.'}
    (BASE/'outputs/comparison.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
