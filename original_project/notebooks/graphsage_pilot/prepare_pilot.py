"""Resmi bölümleri değiştirmeden, sınıf dengeli küçük deneme seçer."""
from pathlib import Path
import ast, csv, io, json, random, zipfile, hashlib
BASE=Path(__file__).resolve().parent
RAW=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\data\raw')
def save(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def signature(x):
    return hashlib.sha256(json.dumps([x['age'],x['sex'],sorted(x['tokens'])]).encode()).hexdigest()
def main():
    out=BASE/'data';out.mkdir(exist_ok=True)
    for name in ['release_evidences.json','release_conditions.json']:
        obj=json.loads((RAW/name).read_text(encoding='utf-8-sig'));save(out/name,obj)
    c=json.loads((out/'release_conditions.json').read_text(encoding='utf-8'))
    classes=sorted(c);save(out/'classes.json',classes)
    assert len(classes)==49
    for split,k in [('train',32),('validate',8)]:
        rng=random.Random(42 if split=='train' else 43)
        buckets={d:[] for d in classes};seen={d:0 for d in classes}
        with zipfile.ZipFile(RAW/f'release_{split}_patients.zip') as z:
            with z.open(z.namelist()[0]) as f:
                for idx,r in enumerate(csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'))):
                    d=r['PATHOLOGY'];seen[d]+=1
                    j=len(buckets[d]) if len(buckets[d])<k else rng.randrange(seen[d])
                    if j<k:
                        x={'id':f'{split}:{idx}','age':int(r['AGE']),'sex':r['SEX'],
                           'tokens':ast.literal_eval(r['EVIDENCES']),'target':d}
                        if len(buckets[d])<k:buckets[d].append(x)
                        else:buckets[d][j]=x
        selected=[x for d in classes for x in buckets[d]]
        assert len(selected)==k*49
        save(out/f'{split}.json',selected)
        print(split,len(selected),flush=True)
    train=json.loads((out/'train.json').read_text(encoding='utf-8'))
    val=json.loads((out/'validate.json').read_text(encoding='utf-8'))
    overlap={signature(x) for x in train}&{signature(x) for x in val}
    save(out/'sampling.json',{'seed_train':42,'seed_validation':43,'method':'per-class reservoir over original split',
                            'train_per_class':32,'validation_per_class':8,'selected_input_overlap':len(overlap),
                            'test_accessed':False,'note':'Balanced pilot; not natural prevalence evaluation.'})
    assert not overlap,'Seçilen eğitim/doğrulama girdilerinde tekrar var; deneme durduruldu.'
if __name__=='__main__':main()
