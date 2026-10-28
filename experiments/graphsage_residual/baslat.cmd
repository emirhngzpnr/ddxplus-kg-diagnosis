@echo off
setlocal
cd /d "%~dp0"
set "PROJECT_PY=%USERPROFILE%\Documents\ddxplus-kg-diagnosis\.venv\Scripts\python.exe"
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
