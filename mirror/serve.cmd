@echo off
cd /d "%~dp0"
echo C++ Russia mirror: starting local server at http://localhost:8000/
start "" cmd /c "timeout /t 1 >nul & start http://localhost:8000/"
where py >nul 2>nul
if %errorlevel%==0 (
  py -m http.server 8000
  goto :eof
)
where python >nul 2>nul
if %errorlevel%==0 (
  python -m http.server 8000
  goto :eof
)
echo Python not found. Start any static HTTP server in this folder and open http://localhost:8000/
pause
