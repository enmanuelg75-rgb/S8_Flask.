@echo off
setlocal
cd /d "%~dp0"
set "PYTHON_EXE="
if exist "%LocalAppData%\Python\pythoncore-3.15-64\python.exe" set "PYTHON_EXE=%LocalAppData%\Python\pythoncore-3.15-64\python.exe"
if not defined PYTHON_EXE for /f "delims=" %%P in ('where python 2^>nul') do if not defined PYTHON_EXE set "PYTHON_EXE=%%P"
if not defined PYTHON_EXE for /f "delims=" %%P in ('where py 2^>nul') do if not defined PYTHON_EXE set "PYTHON_EXE=%%P"
if not defined PYTHON_EXE (
  echo No se encontro Python. Instala Python desde python.org y vuelve a abrir este archivo.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Preparando el entorno de S8...
  "%PYTHON_EXE%" -m venv .venv
  if errorlevel 1 goto error
)
if not exist ".venv\.s8_ready" (
  echo Instalando Flask. Esto solo se hace la primera vez...
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt
  if errorlevel 1 goto error
  type nul > ".venv\.s8_ready"
)
start "S8 Flask" /min ".venv\Scripts\python.exe" main.py
timeout /t 3 /nobreak >nul
start "" "http://127.0.0.1:5000"
echo S8 esta abierto en http://127.0.0.1:5000
exit /b 0
:error
echo No se pudo preparar S8. Revisa tu conexion a Internet e intenta nuevamente.
pause
exit /b 1
