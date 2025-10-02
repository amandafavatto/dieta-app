#!/usr/bin/env python3
"""
Teste para demonstrar o uso dos novos campos de restrições e preferências alimentares
"""

import requests
import json

# URL da API local
API_URL = "http://localhost:5000/api/generate-meal-plan"

# Dados de exemplo com restrições e preferências
test_data = {
    "nome": "João Silva",
    "objetivo": "cutting",
    "nivel_atividade": "moderado",
    "macros": {
        "calories": 2000,
        "protein": 150,
        "carbs": 200,
        "fat": 80
    },
    "peso": 80,
    "altura": 175,
    "idade": 30,
    "sexo": "masculino",
    "cutting_agressivo": False,
    "cutting_fase": "fase1",
    "num_refeicoes": 5,
    
    # NOVOS CAMPOS DE RESTRIÇÕES E PREFERÊNCIAS
    "restricoes_alimentares": [
        "Alergia a camarão",
        "Intolerância à lactose"
    ],
    "preferencias": [
        "Pão francês com ovo no café da manhã",
        "Arroz integral no almoço",
        "Frango grelhado",
        "Batata doce"
    ],
    "alimentos_evitar": [
        "Batata frita",
        "Refrigerante",
        "Doces industrializados",
        "Frituras em geral"
    ]
}

def test_meal_plan_generation():
    """Testa a geração de plano alimentar com restrições e preferências"""
    
    print("🧪 Testando geração de plano alimentar com restrições e preferências...")
    print(f"📋 Dados enviados:")
    print(f"   - Nome: {test_data['nome']}")
    print(f"   - Objetivo: {test_data['objetivo']}")
    print(f"   - Restrições: {', '.join(test_data['restricoes_alimentares'])}")
    print(f"   - Preferências: {', '.join(test_data['preferencias'])}")
    print(f"   - Evitar: {', '.join(test_data['alimentos_evitar'])}")
    print()
    
    try:
        # Faz a requisição para a API
        response = requests.post(API_URL, json=test_data, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            
            if result.get('success'):
                print("✅ Plano alimentar gerado com sucesso!")
                print()
                
                # Mostra o plano alimentar gerado
                meal_plan = result.get('meal_plan', '')
                if meal_plan:
                    print("📝 PLANO ALIMENTAR GERADO:")
                    print("=" * 50)
                    print(meal_plan)
                    print("=" * 50)
                
                # Mostra informações sobre validação
                validation = result.get('validation', {})
                if validation:
                    print(f"\n🔍 VALIDAÇÃO:")
                    print(f"   - Status: {'✅ Válido' if validation.get('is_valid') else '❌ Inválido'}")
                    if validation.get('errors'):
                        print(f"   - Erros: {', '.join(validation['errors'])}")
                
                # Mostra informações sobre adição automática de alimentos
                auto_addition = result.get('auto_addition', {})
                if auto_addition:
                    print(f"\n🤖 ADIÇÃO AUTOMÁTICA DE ALIMENTOS:")
                    print(f"   - Novos alimentos encontrados: {auto_addition.get('new_foods_count', 0)}")
                    if auto_addition.get('new_foods'):
                        print(f"   - Alimentos: {', '.join(auto_addition['new_foods'])}")
                
            else:
                print("❌ Erro na geração do plano alimentar:")
                print(f"   - Status: {result.get('api_status', 'unknown')}")
                print(f"   - Mensagem: {result.get('message', 'Erro desconhecido')}")
                
        else:
            print(f"❌ Erro HTTP {response.status_code}:")
            print(response.text)
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro de conexão: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")

def test_without_preferences():
    """Testa a geração sem restrições/preferências para comparação"""
    
    print("\n" + "="*60)
    print("🧪 Teste de comparação: SEM restrições/preferências")
    print("="*60)
    
    # Remove os campos de preferências
    test_data_simple = test_data.copy()
    test_data_simple.pop('restricoes_alimentares', None)
    test_data_simple.pop('preferencias', None)
    test_data_simple.pop('alimentos_evitar', None)
    
    print("📋 Dados enviados (sem restrições/preferências):")
    print(f"   - Nome: {test_data_simple['nome']}")
    print(f"   - Objetivo: {test_data_simple['objetivo']}")
    print()
    
    try:
        response = requests.post(API_URL, json=test_data_simple, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            
            if result.get('success'):
                print("✅ Plano alimentar gerado com sucesso!")
                meal_plan = result.get('meal_plan', '')
                if meal_plan:
                    print("\n📝 PLANO ALIMENTAR GERADO:")
                    print("=" * 50)
                    print(meal_plan)
                    print("=" * 50)
            else:
                print("❌ Erro na geração do plano alimentar")
                
        else:
            print(f"❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    print("🚀 INICIANDO TESTES DE RESTRIÇÕES E PREFERÊNCIAS ALIMENTARES")
    print("="*70)
    
    # Teste principal com restrições e preferências
    test_meal_plan_generation()
    
    # Teste de comparação sem restrições/preferências
    test_without_preferences()
    
    print("\n🏁 TESTES CONCLUÍDOS!")
    print("\n💡 DICAS DE USO:")
    print("   - restricoes_alimentares: Lista de alergias, intolerâncias, etc.")
    print("   - preferencias: Alimentos que o usuário gosta/prefere")
    print("   - alimentos_evitar: Alimentos que devem ser evitados")
    print("   - Todos os campos são opcionais e aceitam listas de strings")
