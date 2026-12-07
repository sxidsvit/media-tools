@echo off
cd /d "%~dp0"
echo Installing or checking PyInstaller...
python -m pip install --upgrade pip pyinstaller
if %errorlevel% neq 0 (
echo [ERROR] Python or pip not found!
pause
exit /b 1
)

echo Generating QuickMark icon (app_icon.ico)...
python -c "import app; app.generate_quickmark_ico('app_icon.ico')"
if %errorlevel% neq 0 (
echo [ERROR] Failed to generate icon!
pause
exit /b 1
)

echo Building QuickMark.exe...
python -m PyInstaller --noconfirm --onefile --windowed --icon "app_icon.ico" --add-data "app_icon.ico;." --name "QuickMark" app.py
if %errorlevel% neq 0 (
echo [ERROR] Build failed!
pause
exit /b 1
)

echo.
echo ========================================================
echo DONE! Your executable is ready:
echo %~dp0dist\QuickMark.exe
echo ========================================================
pause