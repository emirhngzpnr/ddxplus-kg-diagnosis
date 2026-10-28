from pathlib import Path
import json,collections,sqlite3
BASE=Path(__file__).resolve().parent
PILOT=BASE.parent/'graphsage_pilot'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def main():
    out=BASE/'analysis';out.mkdir(exist_ok=True)
    preds=read(PILOT/'outputs/validation_predictions.json')
    records={r['id']:r for r in read(PILOT/'data/validate.json')}
    evidence=read(PILOT/'data/release_evidences.json')
    errors=[p for p in preds if p['target']!=p['top5'][0]]
    pairs=collections.Counter((p['target'],p['top5'][0]) for p in errors)
    details=[]
    for p in errors:
        r=records[p['id']];decoded=[]
        for token in r['tokens']:
            parts=token.split('_@_',1);code=parts[0];value=parts[1] if len(parts)>1 else '1';m=evidence[code]
            decoded.append({'token':token,'question':m['question_en'],'answer':m['value_meaning'].get(value,{}).get('en',value),'is_default':str(m['default_value'])==value,'is_antecedent':m['is_antecedent']})
        details.append({'id':r['id'],'age':r['age'],'sex':r['sex'],'target':r['target'],'predicted':p['top5'][0],'top5':p['top5'],'observations':decoded})
    save(out/'pilot_error_records.json',details)
    lines=['# Pilot hata analizi','', '392 doğrulama kaydında 25 yanlış ilk öneri var. Aşağıdaki adlar veri setindeki özgün hastalık adlarıdır.','', '| Gerçek tanı | İlk öneri | Hata sayısı |','|---|---|---:|']
    for (a,b),n in pairs.most_common():lines.append(f'| {a} | {b} | {n} |')
    lines+=['','Kronik rinosinüzit ve kararsız anjina sınıflarının her birinde 8 doğrulama kaydının tamamının ilk önerisi yanlış. Toplam yüksek doğruluk bu sınıf sorunlarını gizliyor. Top-3 içinde bulunmaları ilk sıradaki hatayı ortadan kaldırmaz.','', 'Bu tablo hataların nedenini kanıtlamaz. Küçük eğitim örneklemi, kayıtların ortak özellikleri veya modelin temsil kapasitesi etkili olabilir. Kaynak kayıtlardaki sorular ve cevaplar pilot_error_records.json içinde çözümlendi; modelin kararını hangi bulgunun belirlediği henüz ölçülmedi.','']
    for (a,b),n in pairs.most_common():
        group=[r for r in details if r['target']==a and r['predicted']==b]
        count=collections.Counter(o['token'] for r in group for o in r['observations'])
        lines += [f'## {a} → {b}', '', 'Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):','']
        for token,k in count.most_common(5):
            o=next(o for r in group for o in r['observations'] if o['token']==token)
            lines.append(f"- {k}/{n}: {o['question']} → {o['answer']}"+(' (default cevap)' if o['is_default'] else ''))
        lines.append('')
    (out/'PILOT_HATA_ANALIZI.md').write_text('\n'.join(lines),encoding='utf-8')
    manifest=read(BASE/'data/sampling.json');distribution=[]
    with sqlite3.connect(BASE/'data/patients.sqlite') as conn:
        effective=collections.Counter(json.loads(r[0])['target'] for r in conn.execute("SELECT record FROM patients t WHERE t.split='train' AND NOT EXISTS(SELECT 1 FROM patients v WHERE v.split='validate' AND t.signature=v.signature)"))
        duplicate_counts={s:conn.execute('SELECT COUNT(*)-COUNT(DISTINCT signature) FROM patients WHERE split=?',(s,)).fetchone()[0] for s in ['train','validate']}
    for disease in read(BASE/'data/classes.json'):
        distribution.append({'disease':disease,'source_train':manifest['splits']['train']['source_counts'].get(disease,0),'sample_train':manifest['splits']['train']['selected_counts'].get(disease,0),'effective_train':effective[disease],'source_validation':manifest['splits']['validate']['source_counts'].get(disease,0),'sample_validation':manifest['splits']['validate']['selected_counts'].get(disease,0)})
    save(out/'class_distribution.json',distribution)
    save(out/'within_split_duplicate_inputs.json',{'extra_records_sharing_age_sex_sorted_tokens':duplicate_counts,'note':'Counts in sampled original subsets before training exclusions. Retained within splits; not proof of independent patients.'})
    result=BASE/'outputs/results.json'
    if result.exists():
        cm=read(BASE/'outputs/confusion_matrix.json');classes=cm['classes'];matrix=cm['rows_true_columns_predicted'];rows=[]
        for i,c in enumerate(classes):
            support=sum(matrix[i]);tp=matrix[i][i];predicted=sum(r[i] for r in matrix)
            rows.append({'disease':c,'support':support,'correct':tp,'recall':tp/support if support else None,'precision':tp/predicted if predicted else 0,'f1':2*tp/(support+predicted) if support+predicted else 0})
        save(out/'scale_per_class.json',rows)
        pairs=sorted([(matrix[i][j],a,b) for i,a in enumerate(classes) for j,b in enumerate(classes) if i!=j and matrix[i][j]],reverse=True)
        save(out/'scale_confusions.json',[{'true':a,'predicted':b,'count':n} for n,a,b in pairs])
        lines=['# Büyük deneme: sınıf bazında sonuçlar','','| Hastalık | Kayıt | Doğru ilk öneri | Recall | F1 |','|---|---:|---:|---:|---:|']
        for r in sorted(rows,key=lambda r:r['f1']):lines.append(f"| {r['disease']} | {r['support']} | {r['correct']} | {r['recall']:.3f} | {r['f1']:.3f} |")
        (out/'SINIF_SONUCLARI.md').write_text('\n'.join(lines),encoding='utf-8')
    print('Analysis saved.')
if __name__=='__main__':main()
