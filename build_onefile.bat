@echo off
setlocal

cd /d "%~dp0"

if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

python -m PyInstaller --noconfirm --clean --onefile --noconsole --icon="icon.ico" ^
  --exclude-module PyQt5 ^
  --exclude-module PySide2 ^
  --exclude-module PySide6 ^
  --exclude-module torch ^
  --exclude-module functorch ^
  --exclude-module torchvision ^
  --exclude-module torchaudio ^
  --add-data "icon.ico;." ^
  --add-data "pic001.gif;." ^
  --add-data "01.gif;." ^
  --name "SHEET STALKER" "SHEET STALKER.py"

if errorlevel 1 (
  echo Build failed.
  pause
  exit /b 1
)

echo Build complete.
echo EXE file: dist\SHEET STALKER.exe
pause