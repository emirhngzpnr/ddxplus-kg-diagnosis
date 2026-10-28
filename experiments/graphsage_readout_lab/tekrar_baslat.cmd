@echo off
setlocal
cd /d "%~dp0"
set "PROJECT_PY=%USERPROFILE%\Documents\ddxplus-kg-diagnosis\.venv\Scripts\python.exe"
if not exist "%PROJECT_PY%" (
 echo Proje Python ortami bulunamadi.
 pause
 exit /b 1
)
for %%S in (17 123) do (
 for %%V in (baseline late_mean) do (
  echo Basliyor: %%V seed %%S
  "%PROJECT_PY%" train.py --variant %%V --seed %%S
  if errorlevel 1 goto :failed
 )
)
echo Dort tekrar tamamlandi.
echo Sonuclar: outputs\seed_17 ve outputs\seed_123
pause
exit /b 0
:failed
echo Islem durdu. Yukaridaki hatayi kontrol edin.
echo Ayni dosyayi yeniden acinca kayit noktasindan devam eder.
pause
exit /b 1
