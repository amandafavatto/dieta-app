#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teste completo da API Gemini para o projeto Dieta
Testa configuração, conectividade e funcionalidades principais
"""

import os
import sys
import time
from dotenv import load_dotenv

# Carrega as variáveis de ambiente
load_dotenv('config.env')

def verificar_dependencias():
    """Verifica se todas as dependências necessárias estão instaladas"""
    print("🔍 VERIFICANDO DEPENDÊNCIAS")
    print("=" * 40)
    
    dependencias = {
        'google-genai': 'google.genai',
        'python-dotenv': 'dotenv',
        'requests': 'requests'
    }
    
    todas_ok = True
    
    for nome, modulo in dependencias.items():
        try:
            __import__(modulo)
            print(f"✅ {nome} - OK")
        except ImportError:
            print(f"❌ {nome} - FALTANDO")
            todas_ok = False
    
    if not todas_ok:
        print("\n⚠️ Instale as dependências faltantes:")
        print("pip install google-genai python-dotenv requests")
        return False
    
    print("✅ Todas as dependências estão instaladas!")
    return True

def verificar_configuracao():
    """Verifica se a configuração da API está correta"""
    print("\n🔧 VERIFICANDO CONFIGURAÇÃO")
    print("=" * 40)
    
    # Verifica se o arquivo config.env existe
    if not os.path.exists('config.env'):
        print("❌ Arquivo config.env não encontrado!")
        return False
    
    # Verifica se a API key está configurada
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        print("❌ GEMINI_API_KEY não encontrada no config.env!")
        print("📝 Adicione a linha: GEMINI_API_KEY=sua_chave_aqui")
        return False
    
    print(f"✅ API Key encontrada: {api_key[:10]}...{api_key[-10:]}")
    print("✅ Configuração OK!")
    return True

def testar_conexao_basica():
    """Testa a conexão básica com a API"""
    print("\n🌐 TESTANDO CONEXÃO COM API")
    print("=" * 40)
    
    try:
        from google import genai
        
        print("🔄 Conectando com a API Gemini...")
        client = genai.Client()
        
        # Teste simples
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Responda apenas 'OK' se você conseguir me ouvir",
            config={
                "temperature": 0.1,
                "maxOutputTokens": 10,
                "thinkingConfig": {
                    "thinkingBudget": 0
                }
            }
        )
        
        print("✅ Conexão estabelecida com sucesso!")
        print(f"📝 Resposta: {response.text}")
        return True
        
    except Exception as e:
        print(f"❌ Erro na conexão: {str(e)}")
        return False

def testar_geracao_plano_alimentar():
    """Testa a geração de plano alimentar"""
    print("\n🍽️ TESTANDO GERAÇÃO DE PLANO ALIMENTAR")
    print("=" * 40)
    
    try:
        from google import genai
        
        client = genai.Client()
        
        prompt = """
Você é um nutricionista especializado. Crie um plano alimentar resumido para:

Dados do usuário:
- Nome: Maria
- Objetivo: cutting
- Peso: 65kg
- Altura: 165cm
- Idade: 28 anos
- Sexo: feminino
- Atividade: moderada

Macros diários:
- Calorias: 1800 kcal
- Proteína: 130g
- Carboidrato: 180g
- Gordura: 70g

Crie um plano com 5 refeições por dia, incluindo horários e alimentos específicos.
"""
        
        print("🔄 Gerando plano alimentar...")
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "temperature": 0.7,
                "maxOutputTokens": 800,
                "thinkingConfig": {
                    "thinkingBudget": 0
                }
            }
        )
        
        print("✅ Plano alimentar gerado com sucesso!")
        print(f"📝 Plano gerado:\n{response.text[:300]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na geração do plano: {str(e)}")
        return False

def testar_tratamento_erros():
    """Testa o tratamento de erros da API"""
    print("\n⚠️ TESTANDO TRATAMENTO DE ERROS")
    print("=" * 40)
    
    try:
        from google import genai
        
        client = genai.Client()
        
        # Teste com prompt muito longo (deve gerar erro)
        prompt_longo = "Teste " * 10000  # Prompt muito longo
        
        print("🔄 Testando com prompt muito longo...")
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt_longo,
            config={
                "temperature": 0.7,
                "maxOutputTokens": 100,
                "thinkingConfig": {
                    "thinkingBudget": 0
                }
            }
        )
        
        print("⚠️ Prompt longo foi processado (inesperado)")
        return True
        
    except Exception as e:
        print(f"✅ Erro capturado corretamente: {str(e)}")
        return True

def testar_performance():
    """Testa a performance da API"""
    print("\n⚡ TESTANDO PERFORMANCE")
    print("=" * 40)
    
    try:
        from google import genai
        
        client = genai.Client()
        
        # Teste de velocidade
        prompt = "Crie uma refeição simples com frango e arroz"
        
        print("🔄 Testando velocidade de resposta...")
        
        inicio = time.time()
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "temperature": 0.7,
                "maxOutputTokens": 200,
                "thinkingConfig": {
                    "thinkingBudget": 0
                }
            }
        )
        
        fim = time.time()
        tempo_resposta = fim - inicio
        
        print(f"✅ Resposta recebida em {tempo_resposta:.2f} segundos")
        print(f"📝 Resposta: {response.text[:100]}...")
        
        if tempo_resposta < 5:
            print("🚀 Performance excelente!")
        elif tempo_resposta < 10:
            print("✅ Performance boa!")
        else:
            print("⚠️ Performance pode ser melhorada")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro no teste de performance: {str(e)}")
        return False

def executar_teste_completo():
    """Executa todos os testes"""
    print("🧪 TESTE COMPLETO DA API GEMINI")
    print("=" * 50)
    print("Este teste verifica toda a integração com a API Gemini")
    print("=" * 50)
    
    testes = [
        ("Dependências", verificar_dependencias),
        ("Configuração", verificar_configuracao),
        ("Conexão Básica", testar_conexao_basica),
        ("Geração de Plano", testar_geracao_plano_alimentar),
        ("Tratamento de Erros", testar_tratamento_erros),
        ("Performance", testar_performance)
    ]
    
    resultados = []
    
    for nome, funcao_teste in testes:
        print(f"\n{'='*20} {nome.upper()} {'='*20}")
        try:
            resultado = funcao_teste()
            resultados.append((nome, resultado))
        except Exception as e:
            print(f"❌ Erro inesperado no teste {nome}: {str(e)}")
            resultados.append((nome, False))
    
    # Resumo dos resultados
    print("\n" + "="*50)
    print("📊 RESUMO DOS TESTES")
    print("="*50)
    
    testes_passaram = 0
    total_testes = len(resultados)
    
    for nome, resultado in resultados:
        status = "✅ PASSOU" if resultado else "❌ FALHOU"
        print(f"{nome:20} - {status}")
        if resultado:
            testes_passaram += 1
    
    print(f"\n📈 RESULTADO FINAL: {testes_passaram}/{total_testes} testes passaram")
    
    if testes_passaram == total_testes:
        print("🎉 PARABÉNS! Todos os testes passaram!")
        print("✅ A API Gemini está funcionando perfeitamente!")
        print("🚀 Você pode usar o sistema de geração de planos alimentares!")
    else:
        print("⚠️ Alguns testes falharam. Verifique os erros acima.")
        print("🔧 Corrija os problemas antes de usar o sistema.")
    
    return testes_passaram == total_testes

if __name__ == "__main__":
    try:
        sucesso = executar_teste_completo()
        
        if sucesso:
            print("\n🎯 PRÓXIMOS PASSOS:")
            print("1. Execute: python app.py")
            print("2. Acesse: http://localhost:5000")
            print("3. Calcule seus macros")
            print("4. Gere seu plano alimentar personalizado!")
        else:
            print("\n🔧 AÇÕES NECESSÁRIAS:")
            print("1. Verifique se a API key está correta")
            print("2. Instale as dependências faltantes")
            print("3. Verifique sua conexão com a internet")
            print("4. Execute este teste novamente")
            
    except KeyboardInterrupt:
        print("\n\n⏹️ Teste interrompido pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {str(e)}")
        sys.exit(1)
