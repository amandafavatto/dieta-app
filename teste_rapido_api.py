#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teste rápido da API Gemini - Versão simplificada
"""

import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente
load_dotenv('config.env')

def teste_rapido_api():
    """Teste rápido e direto da API"""
    print("🚀 TESTE RÁPIDO DA API GEMINI")
    print("=" * 40)
    
    # 1. Verificar configuração
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ API Key não encontrada!")
        return False
    
    print(f"✅ API Key: {api_key[:10]}...{api_key[-10:]}")
    
    # 2. Testar conexão
    try:
        from google import genai
        
        print("🔄 Testando conexão...")
        client = genai.Client()
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Responda apenas 'CONECTADO' se você conseguir me ouvir",
            config={
                "temperature": 0.1,
                "maxOutputTokens": 10,
                "thinkingConfig": {"thinkingBudget": 0}
            }
        )
        
        print(f"✅ Resposta: {response.text}")
        
        # 3. Teste de plano alimentar simples
        print("\n🔄 Testando geração de plano alimentar...")
        
        prompt = """
Crie um plano alimentar simples para cutting:
- 3 refeições por dia
- Foco em proteína
- Resposta curta e prática
"""
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "temperature": 0.7,
                "maxOutputTokens": 300,
                "thinkingConfig": {"thinkingBudget": 0}
            }
        )
        
        print("✅ Plano alimentar gerado!")
        print(f"📝 Plano:\n{response.text}")
        
        print("\n🎉 TESTE CONCLUÍDO COM SUCESSO!")
        print("✅ A API está funcionando perfeitamente!")
        return True
        
    except Exception as e:
        print(f"❌ Erro: {str(e)}")
        return False

if __name__ == "__main__":
    teste_rapido_api()
