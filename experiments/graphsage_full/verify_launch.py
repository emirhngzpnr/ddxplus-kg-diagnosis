"""Tiny CPU-only launch/resume check; not full training or a performance experiment."""
from pathlib import Path
import sqlite3,shutil,json,torch
from train_full import run,read,save,sha
BASE=Path(__file__).resolve().parent
def main():
    root=BASE/'launch_check'
    if root.exists():raise RuntimeError('Preserve existing launch check; use its report.')
    data=root/'data';data.mkdir(parents=True)
    for name in ['classes.json','release_conditions.json','release_evidences.json']:shutil.copy2(BASE/'data'/name,data/name)
    src=sqlite3.connect(f'file:{(BASE/"data/patients.sqlite").as_posix()}?mode=ro',uri=True);dst=sqlite3.connect(data/'patients.sqlite')
    dst.execute('CREATE TABLE patients(split TEXT,idx INTEGER,record TEXT,PRIMARY KEY(split,idx))')
    for s,n in [('train',32),('validate',16)]:dst.executemany('INSERT INTO patients VALUES(?,?,?)',src.execute('SELECT split,idx,record FROM patients WHERE split=? ORDER BY idx LIMIT ?',(s,n)).fetchall())
    dst.commit();dst.close();src.close();save(data/'ready.json',{'technical_smoke_test':True,'train_n':32,'validation_n':16,'test_used':False,'database_sha256':sha(data/'patients.sqlite')})
    run(data,root/'uninterrupted',device='cpu',limit=32,max_epochs=2,save_every=1)
    run(data,root/'resumed',device='cpu',limit=32,max_epochs=2,save_every=1,stop_after_batches=1)
    ck=torch.load(root/'resumed/last_checkpoint.pt',weights_only=True);assert ck['state']['cursor']==16
    run(data,root/'resumed',device='cpu',limit=32,max_epochs=2,save_every=1)
    a=torch.load(root/'uninterrupted/last_checkpoint.pt',weights_only=True);b=torch.load(root/'resumed/last_checkpoint.pt',weights_only=True)
    assert all(torch.equal(a['model'][k],b['model'][k]) for k in a['model'])
    assert a['state']['history']==b['state']['history']
    before=(root/'resumed/results.json').read_bytes()
    run(data,root/'resumed',device='cpu',limit=32,max_epochs=2,save_every=1)
    assert before==(root/'resumed/results.json').read_bytes()
    save(BASE/'launch_check_result.json',{'train_n':32,'validation_n':16,'cpu_uninterrupted_vs_resumed_weights_exact_match':True,'metrics_exact_match':True,'completed_run_not_restarted':True,'test_accessed':False,'full_training_started':False,'note':'Technical check only. CUDA can be numerically nondeterministic.'})
    print('Launch, interruption/resume and completed-run protection checks passed.')
if __name__=='__main__':main()
