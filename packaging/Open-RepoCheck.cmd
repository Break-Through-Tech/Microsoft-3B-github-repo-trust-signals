@echo off
setlocal
if exist "%~dp0repocheck.exe" (
  "%~dp0repocheck.exe" %*
  goto finish
)
if exist "%~dp0..\dist\repocheck.exe" (
  "%~dp0..\dist\repocheck.exe" %*
  goto finish
)
where repocheck >nul 2>nul
if not errorlevel 1 (
  repocheck %*
  goto finish
)
echo Install with uv tool install "PATH TO THIS CHECKOUT", then reopen the terminal.
echo Or place the verified standalone repocheck.exe beside this launcher.
:finish
echo.
pause
