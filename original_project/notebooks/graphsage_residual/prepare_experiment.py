"""Create an isolated trainer from the already verified full-run trainer."""
from pathlib import Path
ROOT=Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks'
BASE=Path(__file__).resolve().parent
source=(ROOT/'graphsage_full/train_full.py').read_text(encoding='utf-8-sig')
source=source.replace('BASE=Path(__file__).resolve().parent',"BASE=Path(__file__).resolve().parent\nROOT=Path.home()/'Documents/ddxplus-kg-diagnosis/notebooks'\nDATA=ROOT/'graphsage_full/data'\nsys.path.insert(0,str(ROOT/'graphsage_full'))")
source=source.replace("BASE.parent/'graphsage_pilot'","ROOT/'graphsage_pilot'")
source=source.replace('from train_pilot import Encoder,KGGraphSAGE','from train_pilot import Encoder\nfrom residual_model import KGGraphSAGE')
source=source.replace("'selection':'minimum validation cross entropy'","'architecture':'residual GraphSAGE; ReLU((message+previous)/2); no sample weighting','selection':'minimum validation cross entropy'")
source=source.replace("sha(BASE.parent/'graphsage_pilot/train_pilot.py')","sha(ROOT/'graphsage_pilot/train_pilot.py'),'residual_code_sha256':sha(BASE/'residual_model.py')")
source=source.replace("BASE/'data/ready.json'","DATA/'ready.json'").replace("BASE/'data/patients.sqlite'","DATA/'patients.sqlite'").replace("BASE/'data'/name","DATA/name").replace("run(BASE/'data',out)","run(DATA,out)")
assert "run(DATA,out)" in source and 'residual_code_sha256' in source
compile(source,'train_residual.py','exec')
(BASE/'train_residual.py').write_text(source,encoding='utf-8')
compare=(ROOT/'graphsage_weighted/compare_results.py').read_text(encoding='utf-8-sig')
(BASE/'compare_results.py').write_text(compare,encoding='utf-8')
(BASE/'baseline_validation.json').write_bytes((ROOT/'graphsage_full/outputs/best_validation.json').read_bytes())
launcher='''@echo off
setlocal
cd /d "%~dp0"
set "PROJECT_PY=%USERPROFILE%\\Documents\\ddxplus-kg-diagnosis\\.venv\\Scripts\\python.exe"
if not exist "%PROJECT_PY%" (
 echo Python bulunamadi: %PROJECT_PY%
 pause
 exit /b 1
)
"%PROJECT_PY%" train_residual.py
if errorlevel 1 (
 echo Egitim tamamlanmadi. Yukaridaki hatayi kontrol edin.
 pause
 exit /b 1
)
"%PROJECT_PY%" compare_results.py
echo Islem bitti. outputs klasorundeki sonuclari kontrol edin.
pause
'''
(BASE/'baslat.cmd').write_bytes(launcher.replace('\n','\r\n').encode('ascii'))
print('Isolated residual experiment prepared. No full training started.')
