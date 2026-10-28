"""Create a separate GraphSAGE experiment; never starts full training."""
from pathlib import Path
import json,shutil
BASE=Path(__file__).resolve().parent
ORIGINAL=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full\train_full.py')
TARGET=BASE.parent/'graphsage_weighted'
def main():
    TARGET.mkdir(exist_ok=True)
    cfg=json.loads((BASE/'outputs/candidate_loss_weights.json').read_text(encoding='utf-8'));cfg['status']='prepared; not trained'
    (TARGET/'loss_weights.json').write_text(json.dumps(cfg,indent=2),encoding='utf-8')
    source=ORIGINAL.read_text(encoding='utf-8')
    source=source.replace('BASE=Path(__file__).resolve().parent','BASE=Path(__file__).resolve().parent\nDATA=BASE.parent/"graphsage_full/data"\nsys.path.insert(0,str(BASE.parent/"graphsage_full"))')
    source=source.replace("from prepare_full import prepare,read,save,sha","from prepare_full import prepare,read,save,sha\nfrom weighting import sample_weights, WEIGHTS")
    needle="    identity={'config':config"
    assert source.count(needle)==1
    source=source.replace(needle,"    config['loss']='mean(sample_weight * cross_entropy); class-normalized acute subgroup weighting'\n    config['loss_weights']=WEIGHTS\n    identity={'config':config")
    source=source.replace("'training_code_sha256':sha(Path(__file__)),","'training_code_sha256':sha(Path(__file__)),'weighting_code_sha256':sha(BASE/'weighting.py'),")
    needle="s=model(batch);loss=F.cross_entropy(s,batch['patient'].y)"
    assert source.count(needle)==1
    source=source.replace(needle,"s=model(batch);loss=(F.cross_entropy(s,batch['patient'].y,reduction='none')*sample_weights(batch,enc)).mean()")
    source=source.replace("BASE/'data/patients.sqlite'","DATA/'patients.sqlite'").replace("BASE/'data/ready.json'","DATA/'ready.json'").replace("BASE/'data'/name","DATA/name").replace("run(BASE/'data',out)","run(DATA,out)")
    source=source.replace('Resumable full GraphSAGE training. Only train and validate datasets are used.','Separate weighted-loss GraphSAGE experiment. Uses existing full train/validate; no test.')
    (TARGET/'train_weighted.py').write_text(source,encoding='utf-8')
    (TARGET/'baslat.cmd').write_text('@echo off\nchcp 65001 >nul\ncd /d "%~dp0"\n"%~dp0..\\..\\.venv\\Scripts\\python.exe" -u train_weighted.py\necho.\necho Egitim tamamlandi veya durdu. Yukaridaki mesaji kontrol edin.\npause\n',encoding='utf-8')
    print('Prepared separate experiment. Full training was not started.')
if __name__=='__main__':main()
