@echo off
rem Build the site and preview it at http://127.0.0.1:8000/
cd /d "%~dp0"
python tools\build.py || exit /b 1
cd public
python -m http.server 8000 --bind 127.0.0.1
