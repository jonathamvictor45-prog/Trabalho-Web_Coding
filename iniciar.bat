@echo off
REM ==========================================================
REM  My Nassau Academy - da dois cliques e o site abre sozinho
REM  (instala o que falta, cria o banco na 1a vez e liga o servidor)
REM ==========================================================
cd /d "%~dp0backend"

if not exist config.py copy config.example.py config.py >nul

where py >nul 2>nul
if %errorlevel%==0 (set PY=py) else (set PY=python)

echo [1/3] Instalando dependencias...
%PY% -m pip install -r requirements.txt -q
if errorlevel 1 goto erro

if not exist ".banco_ok" (
  echo [2/3] Criando o banco de dados...
  %PY% criar_banco.py
  if errorlevel 1 goto erro
  echo ok> .banco_ok
) else (
  echo [2/3] Banco ja criado.
)

echo [3/3] Ligando o site em http://127.0.0.1:5000
start "" http://127.0.0.1:5000
%PY% app.py
goto fim

:erro
echo.
echo Algo deu errado. Leia a mensagem acima.
:fim
pause
