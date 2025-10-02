@echo off
echo ========================================
echo  CONFIGURACAO GIT PARA DIETA APP
echo ========================================
echo.

echo Verificando se Git esta instalado...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Git nao esta instalado!
    echo.
    echo SOLUCAO:
    echo 1. Baixe Git em: https://git-scm.com/download/win
    echo 2. Instale o Git
    echo 3. Execute este script novamente
    echo.
    pause
    exit /b 1
)

echo Git encontrado! Continuando...
echo.

echo ========================================
echo  CONFIGURACAO INICIAL
echo ========================================

echo Configurando Git...
echo Digite seu nome completo:
set /p USER_NAME=
echo Digite seu email do GitHub:
set /p USER_EMAIL=

git config --global user.name "%USER_NAME%"
git config --global user.email "%USER_EMAIL%"

echo.
echo ========================================
echo  INICIALIZANDO REPOSITORIO
echo ========================================

echo Inicializando repositorio Git...
git init

echo Adicionando arquivos...
git add .

echo Fazendo commit inicial...
git commit -m "Initial commit: Aplicacao Dieta pronta para deployment"

echo.
echo ========================================
echo  CONECTANDO AO GITHUB
echo ========================================

echo Digite a URL do seu repositorio GitHub:
echo (Exemplo: https://github.com/seu-usuario/dieta-app.git)
set /p REPO_URL=

echo Conectando ao GitHub...
git remote add origin %REPO_URL%

echo Configurando branch principal...
git branch -M main

echo Enviando arquivos para GitHub...
git push -u origin main

echo.
echo ========================================
echo  SUCESSO!
echo ========================================
echo.
echo Seu repositorio foi criado com sucesso!
echo.
echo PROXIMOS PASSOS:
echo 1. Acesse: https://render.com
echo 2. Conecte seu repositorio GitHub
echo 3. Configure as variaveis de ambiente
echo 4. Deploy!
echo.
pause
