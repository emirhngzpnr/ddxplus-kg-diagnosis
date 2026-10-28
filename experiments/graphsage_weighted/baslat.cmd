@echo off
setlocal
chcp 65001 >nul
set "PROJECT_DIR=%USERPROFILE%\Documents\ddxplus-kg-diagnosis"
set "PYTHON_EXE=%PROJECT_DIR%\.venv\Scripts\python.exe"
set "TRAIN_DIR=%PROJECT_DIR%\notebooks\graphsage_weighted"
if not exist "%PYTHON_EXE%" goto missing_python
if not exist "%TRAIN_DIR%\train_weighted.py" goto missing_script
cd /d "%TRAIN_DIR%"
if errorlevel 1 goto missing_script
echo Python: "%PYTHON_EXE%"
echo Klasor: "%TRAIN_DIR%"
if /I "%~1"=="--check" goto check_only
"%PYTHON_EXE%" -u "%TRAIN_DIR%\train_weighted.py"
set "TRAIN_EXIT=%ERRORLEVEL%"
echo.
if not "%TRAIN_EXIT%"=="0" echo Program hata koduyla durdu: %TRAIN_EXIT%. Yukaridaki hata metnini paylasin.
if "%TRAIN_EXIT%"=="0" echo Program sonlandi. Tamamlanma veya durma durumunu yukaridan kontrol edin.
pause
exit /b %TRAIN_EXIT%
:check_only
"%PYTHON_EXE%" -c "import sys, torch, train_weighted; print('Python:',sys.executable); print('CUDA:',torch.cuda.is_available()); print('Data:',train_weighted.DATA); print('CHECK PASSED - training not started')"
exit /b %ERRORLEVEL%
:missing_python
echo Python bulunamadi: "%PYTHON_EXE%"
pause
exit /b 1
:missing_script
echo Egitim dosyasi veya klasoru bulunamadi: "%TRAIN_DIR%"
pause
exit /b 1
