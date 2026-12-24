@echo off
rem Membuka game di jendela sendiri dan meminta browser memakai GPU kencang (NVIDIA/AMD).
rem Profil terpisah diperlukan karena Edge yang sudah terbuka mengabaikan pengaturan GPU.
set "EDGE=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" set "EDGE=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
if not exist "%EDGE%" (start "" "%~dp0index.html" & exit /b)
start "" "%EDGE%" --user-data-dir="%LOCALAPPDATA%\SeribuTebasan" --no-first-run --no-default-browser-check --force_high_performance_gpu --start-maximized --app="file:///%~dp0index.html"
