@echo off
setlocal
cd /d "%~dp0"
echo Installing required packages...
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
if errorlevel 1 (
  echo Package installation failed. Check Python and internet connection.
  pause
  exit /b 1
)
echo Building Windows executable...
py -m PyInstaller --clean --onefile --console --name project project.py
if errorlevel 1 (
  echo EXE build failed.
  pause
  exit /b 1
)
copy /Y customer_support_data.csv dist\customer_support_data.csv
echo.
echo BUILD COMPLETE: dist\project.exe
echo Keep customer_support_data.csv beside project.exe.
pause
