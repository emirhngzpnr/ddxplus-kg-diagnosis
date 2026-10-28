@echo off
setlocal
cd /d "%~dp0"
set "PROJECT_PY=%USERPROFILE%\Documents\ddxplus-kg-diagnosis\.venv\Scripts\python.exe"
if not exist "%PROJECT_PY%" (
 echo Proje Python ortami bulunamadi.
 pause
 exit /b 1
)
"%PROJECT_PY%" train.py --variant all --seed 42
if errorlevel 1 (
 echo Islem durdu. Yukaridaki hata mesajini kontrol edin.
) else (
 echo Bes deney tamamlandi. outputs\seed_42\comparison.json dosyasini kontrol edin.
)
pause
