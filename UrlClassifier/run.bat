@echo off
setlocal
cd /d "%~dp0"
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY goto nopython
%PY% -c "import sys, tkinter; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if errorlevel 1 goto badpython
%PY% app.py
if errorlevel 1 (
  echo.
  echo The app closed with an error - see the message above.
  pause
)
goto :eof

:nopython
echo Python was not found on this PC.
echo Install Python 3.10 or newer from https://www.python.org/downloads/
echo (tick "Add python.exe to PATH" and keep the "tcl/tk and IDLE" option), then run this file again.
pause
goto :eof

:badpython
echo Python 3.10 or newer with Tkinter is required, but the Python found here does not qualify.
echo If you only have the Microsoft Store shortcut, install Python from https://www.python.org/downloads/
echo and keep the "tcl/tk and IDLE" option selected.
pause
