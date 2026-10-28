@echo off
chcp 65001 >nul
cd /d "%~dp0"
"%~dp0..\..\.venv\Scripts\python.exe" -u train_full.py
echo.
echo Egitim tamamlandi veya durdu. Yukaridaki mesaji kontrol edin.
pause
