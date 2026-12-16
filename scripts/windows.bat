@echo off
cd /d "%~dp0.."
for %%i in (minimal files deep) do (
    py -3 -m src --vfs examples/%%i.csv --script examples/storage.txt --batch
    if errorlevel 1 exit /b 1
)
py -3 -m src --vfs examples/deep.csv --script examples/basic.txt
