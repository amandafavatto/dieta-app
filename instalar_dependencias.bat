@echo off
echo ========================================
echo   INSTALACAO DAS DEPENDENCIAS
echo ========================================
echo.

echo Instalando dependencias do Python...
pip install -r requirements.txt

echo.
echo ========================================
echo   CONFIGURACAO DA API DO GOOGLE AI
echo ========================================
echo.
echo Para usar a funcionalidade de gerar planos alimentares personalizados,
echo voce precisa configurar sua API key do Google AI Studio.
echo.
echo 1. Acesse: https://aistudio.google.com/api-keys
echo 2. Crie uma API key
echo 3. Edite o arquivo config.env e substitua a chave:
echo.
echo    GEMINI_API_KEY=sua_api_key_aqui
echo.
echo 4. Execute a aplicacao: python app.py
echo.
echo 5. Para testar a integracao: python test_gemini_api.py
echo.
echo ========================================
echo   INSTALACAO CONCLUIDA!
echo ========================================
echo.
echo A aplicacao esta pronta para uso!
echo Sem a API key, voce ainda pode usar a calculadora de macros,
echo mas o plano alimentar sera basico.
echo.
pause
