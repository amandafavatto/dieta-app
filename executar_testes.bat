@echo off
echo ========================================
echo   TESTES DE DISTRIBUIÇÃO DE REFEIÇÕES
echo ========================================
echo.

echo Verificando se a aplicação está rodando...
python -c "import requests; requests.get('http://localhost:5000')" 2>nul
if %errorlevel% neq 0 (
    echo.
    echo ❌ Aplicação não está rodando!
    echo 💡 Execute primeiro: python app.py
    echo.
    pause
    exit /b 1
)

echo ✅ Aplicação está rodando!
echo.
echo Executando testes automatizados...
echo.

python test_refeicoes.py

echo.
echo ========================================
echo   TESTES CONCLUÍDOS
echo ========================================
echo.
echo 📋 Para testes manuais detalhados, consulte:
echo    - CENARIOS_TESTE_REFEICOES.md
echo    - dados_teste.json
echo.
pause
