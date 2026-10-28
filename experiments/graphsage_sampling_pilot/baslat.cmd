@echo off
setlocal
cd /d "%~dp0"
set "PROJECT_PY=%USERPROFILE%\Documents\ddxplus-kg-diagnosis\.venv\Scripts\python.exe"
if not exist "%PROJECT_PY%" (
 echo Python bulunamadi.
 pause
 exit /b 1
)
"%PROJECT_PY%" pilot.py
if errorlevel 1 (
 echo Islem hata ile durdu. Yukaridaki mesaji kontrol edin.
) else (
 echo Pilot tamamlandi. outputs\comparison.json dosyasini kontrol edin.
)
pause
