@echo off
echo ===========================================
echo  🥗 Setup - Calculadora de Macros
echo ===========================================
echo.
echo Criando ambiente virtual Python...
py -m venv venv
echo.
echo Ativando ambiente virtual...
call venv\Scripts\activate.bat
echo.
echo Instalando dependencias...
pip install -r requirements.txt
echo.
echo ===========================================
echo ✅ Setup concluído com sucesso!
echo ===========================================
echo.
echo Para executar a aplicacao:
echo 1. Execute: run.bat
echo 2. Ou manualmente:
echo    - venv\Scripts\activate.bat
echo    - python app.py
echo.
pause
