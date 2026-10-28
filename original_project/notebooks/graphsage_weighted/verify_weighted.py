"""Tiny CPU diagnostic for weighting and resume; not the full experiment."""
from pathlib import Path
import json,sqlite3,shutil
import torch
from torch_geometric.loader import DataLoader
from train_weighted import run,Encoder,read,save,sha,DATA
from weighting import sample_weights,WEIGHTS
BASE=Path(__file__).resolve().parent
def main():
    root=BASE/'launch_check';data=root/'data'
    if root.exists():raise RuntimeError('Keep existing launch check.')
    data.mkdir(parents=True)
    with sqlite3.connect(f'file:{(DATA/"patients.sqlite").as_posix()}?mode=ro',uri=True) as db:
        rows=[json.loads(r) for (r,) in db.execute("SELECT record FROM patients WHERE split='train' AND json_extract(record,'$.target') IN ('Acute rhinosinusitis','Chronic rhinosinusitis') LIMIT 500")]
    hard=next(r for r in rows if r['target']=='Acute rhinosinusitis' and not any(t.split('_@_')[0] in ('E_91','E_209') for t in r['tokens']))
    easy=next(r for r in rows if r['target']=='Acute rhinosinusitis' and any(t.split('_@_')[0] in ('E_91','E_209') for t in r['tokens']))
    chronic=next(r for r in rows if r['target']=='Chronic rhinosinusitis')
    for name in ['classes.json','release_conditions.json','release_evidences.json']:shutil.copy2(DATA/name,data/name)
    enc=Encoder(data);g=next(iter(DataLoader([enc.labeled(r) for r in [hard,easy,chronic]],batch_size=3)))
    weights=sample_weights(g,enc);assert torch.allclose(weights,torch.tensor([2.,WEIGHTS['other_acute_weight'],1.]))
    no_labels=enc.graph(hard);changed=enc.graph(dict(hard,target='arbitrary'))
    for kind in no_labels.node_types:
        for key,v in no_labels[kind].items():
            if torch.is_tensor(v):assert torch.equal(v,changed[kind][key])
    with sqlite3.connect(data/'patients.sqlite') as db:
        db.execute('CREATE TABLE patients(split TEXT,idx INTEGER,record TEXT,PRIMARY KEY(split,idx))')
        for split,n in [('train',32),('validate',12)]:db.executemany('INSERT INTO patients VALUES(?,?,?)',[(split,i,json.dumps([hard,easy,chronic][i%3])) for i in range(n)])
    save(data/'ready.json',{'technical_smoke_only':True,'database_sha256':sha(data/'patients.sqlite')})
    run(data,root/'reference',device='cpu',limit=32,max_epochs=2,save_every=1)
    run(data,root/'resumed',device='cpu',limit=32,max_epochs=2,save_every=1,stop_after_batches=1)
    run(data,root/'resumed',device='cpu',limit=32,max_epochs=2,save_every=1)
    a=torch.load(root/'reference/last_checkpoint.pt',weights_only=True);b=torch.load(root/'resumed/last_checkpoint.pt',weights_only=True)
    assert all(torch.equal(a['model'][k],b['model'][k]) for k in a['model'])
    assert a['state']['history']==b['state']['history']
    save(BASE/'launch_check_result.json',{'weights_match_three_cases':True,'target_not_in_graph_features':True,'cpu_resume_matches_uninterrupted_exactly':True,'full_training_started':False,'test_accessed':False,'technical_data':'32 repeated training / 12 repeated validation examples; NOT a performance estimate'})
    print('Weighted loss and resume checks passed.')
if __name__=='__main__':main()
