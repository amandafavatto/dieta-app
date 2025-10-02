#!/usr/bin/env python3
"""
Teste Completo das Novas Funcionalidades
Valida todas as funcionalidades implementadas nos próximos passos
"""

import requests
import json
import sys
from datetime import datetime

# Configuração do servidor
BASE_URL = "http://localhost:5000"

def test_auto_food_addition():
    """Testa o serviço de adição automática de alimentos"""
    print("=" * 60)
    print("TESTE: SERVIÇO DE ADIÇÃO AUTOMÁTICA DE ALIMENTOS")
    print("=" * 60)
    
    # Teste 1: Processar plano alimentar para novos alimentos
    print("1. Testando processamento de plano alimentar...")
    
    meal_plan_text = """
    CAFÉ DA MANHÃ:
    • Aveia (50g) - kcal: 200 | proteina: 7g | carbo: 35g | gordura: 4g
    • Banana (1 unidade) - kcal: 100 | proteina: 1g | carbo: 25g | gordura: 0g
    • Leite desnatado (200ml) - kcal: 100 | proteina: 17g | carbo: 10g | gordura: 8g
    
    LANCHE:
    • Maçã (1 unidade) - kcal: 80 | proteina: 0.5g | carbo: 20g | gordura: 0.3g
    
    ALMOÇO:
    • Frango grelhado (150g) - kcal: 250 | proteina: 45g | carbo: 0g | gordura: 6g
    • Arroz integral (100g) - kcal: 350 | proteina: 8g | carbo: 75g | gordura: 2g
    • Brócolis (100g) - kcal: 35 | proteina: 3g | carbo: 7g | gordura: 0.5g
    """
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/process-meal-plan-for-new-foods",
            json={
                'meal_plan': meal_plan_text,
                'auto_add': False  # Apenas identifica, não adiciona
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                result = data['result']
                print(f"   ✓ Plano processado com sucesso")
                print(f"   📊 Alimentos extraídos: {result['summary']['total_extracted']}")
                print(f"   📚 Alimentos adicionados: {result['summary']['total_added']}")
                print(f"   ❌ Falhas: {result['summary']['total_failed']}")
                
                if result['extracted_foods']:
                    print("   🍎 Alimentos identificados:")
                    for food in result['extracted_foods'][:5]:  # Mostra apenas os 5 primeiros
                        print(f"      - {food['name']}")
            else:
                print(f"   ❌ Erro: {data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()
    
    # Teste 2: Obter informações nutricionais de um alimento
    print("2. Testando obtenção de informações nutricionais...")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/get-food-nutrition",
            json={'food_name': 'Quinoa'},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                nutrition = data['nutrition_data']
                print(f"   ✓ Informações obtidas para: {nutrition['nome']}")
                print(f"   📊 {nutrition['kcal']} kcal, {nutrition['prot']}g proteína, {nutrition['carb']}g carboidrato, {nutrition['fat']}g gordura")
            else:
                print(f"   ❌ Erro: {data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()
    
    # Teste 3: Adicionar alimento automaticamente
    print("3. Testando adição automática de alimento...")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/add-food-automatically",
            json={'food_name': 'Batata Doce'},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"   ✓ Alimento adicionado: {data['nutrition_data']['nome']}")
                print(f"   📊 {data['nutrition_data']['kcal']} kcal, {data['nutrition_data']['prot']}g proteína")
            else:
                print(f"   ❌ Erro: {data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()

def test_macro_validation():
    """Testa o serviço de validação de macros"""
    print("=" * 60)
    print("TESTE: SERVIÇO DE VALIDAÇÃO DE MACROS")
    print("=" * 60)
    
    # Teste 1: Classificar tipo de alimento
    print("1. Testando classificação de tipos de alimentos...")
    
    test_foods = ['Frango grelhado', 'Maçã', 'Arroz integral', 'Queijo minas', 'Salmão']
    
    for food in test_foods:
        try:
            response = requests.post(
                f"{BASE_URL}/api/classify-food-type",
                json={'food_name': food},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print(f"   ✓ {food} → {data['food_type']}")
                else:
                    print(f"   ❌ Erro para {food}: {data.get('error')}")
            else:
                print(f"   ❌ Erro HTTP {response.status_code} para {food}")
                
        except Exception as e:
            print(f"   ❌ Erro para {food}: {str(e)}")
    
    print()
    
    # Teste 2: Validar macros de um alimento
    print("2. Testando validação de macros...")
    
    test_nutrition = {
        'nome': 'Frango grelhado',
        'porcao': '100g',
        'kcal': 165,
        'prot': 31,
        'carb': 0,
        'fat': 3.6
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/validate-food-macros",
            json={
                'food_name': 'Frango grelhado',
                'nutrition_data': test_nutrition
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                validation = data['validation']
                print(f"   ✓ Validação concluída para: {validation['food_name']}")
                print(f"   📊 Tipo: {validation['food_type']}")
                print(f"   ⭐ Score: {validation['score']:.1f}/10")
                print(f"   ✅ Válido: {'Sim' if validation['is_valid'] else 'Não'}")
                
                if validation['warnings']:
                    print("   ⚠️  Warnings:")
                    for warning in validation['warnings']:
                        print(f"      - {warning}")
                
                if validation['suggestions']:
                    print("   💡 Sugestões:")
                    for suggestion in validation['suggestions']:
                        print(f"      - {suggestion}")
            else:
                print(f"   ❌ Erro: {data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()
    
    # Teste 3: Validar múltiplos alimentos
    print("3. Testando validação de múltiplos alimentos...")
    
    test_foods_data = [
        {
            'nome': 'Frango grelhado',
            'porcao': '100g',
            'kcal': 165,
            'prot': 31,
            'carb': 0,
            'fat': 3.6
        },
        {
            'nome': 'Maçã',
            'porcao': '100g',
            'kcal': 52,
            'prot': 0.3,
            'carb': 14,
            'fat': 0.2
        },
        {
            'nome': 'Arroz integral',
            'porcao': '100g',
            'kcal': 111,
            'prot': 2.6,
            'carb': 23,
            'fat': 0.9
        }
    ]
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/validate-multiple-foods",
            json={'foods_data': test_foods_data},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                results = data['results']
                print(f"   ✓ Validação de {results['total_foods']} alimentos concluída")
                print(f"   ✅ Válidos: {results['valid_foods']}")
                print(f"   ❌ Inválidos: {results['invalid_foods']}")
                print(f"   ⭐ Score médio: {results['average_score']:.1f}/10")
            else:
                print(f"   ❌ Erro: {data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()

def test_dashboard():
    """Testa o dashboard de estatísticas"""
    print("=" * 60)
    print("TESTE: DASHBOARD DE ESTATÍSTICAS")
    print("=" * 60)
    
    # Teste 1: Acessar dashboard
    print("1. Testando acesso ao dashboard...")
    
    try:
        response = requests.get(f"{BASE_URL}/dashboard", timeout=30)
        
        if response.status_code == 200:
            print("   ✓ Dashboard acessível")
            if "Dashboard - Estatísticas da Biblioteca de Alimentos" in response.text:
                print("   ✓ Conteúdo do dashboard carregado corretamente")
            else:
                print("   ⚠️  Conteúdo do dashboard pode estar incompleto")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()
    
    # Teste 2: Estatísticas de adição automática
    print("2. Testando estatísticas de adição automática...")
    
    try:
        response = requests.get(f"{BASE_URL}/api/auto-addition-statistics", timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data['statistics']
                print(f"   ✓ Estatísticas obtidas")
                print(f"   📊 Total de adições: {stats['total_additions']}")
                if stats['last_addition']:
                    print(f"   🕒 Última adição: {stats['last_addition']['food_name']} em {stats['last_addition']['timestamp']}")
                else:
                    print("   🕒 Nenhuma adição registrada ainda")
            else:
                print(f"   ❌ Erro: {data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()

def test_production_meal_plan():
    """Testa geração de plano alimentar em produção"""
    print("=" * 60)
    print("TESTE: GERAÇÃO DE PLANO ALIMENTAR EM PRODUÇÃO")
    print("=" * 60)
    
    # Dados de teste realistas
    test_data = {
        "nome": "João Silva",
        "idade": 30,
        "peso": 75.0,
        "altura": 175.0,
        "sexo": "masculino",
        "nivel_atividade": "moderado",
        "objetivo": "perda_peso",
        "num_refeicoes": 5,
        "cutting_agressivo": False,
        "restricoes": []
    }
    
    print("1. Calculando macros...")
    
    try:
        # Calcula macros
        macros_response = requests.post(
            f"{BASE_URL}/api/calculate-macros",
            json=test_data,
            timeout=30
        )
        
        if macros_response.status_code == 200:
            macros_data = macros_response.json()
            if macros_data.get('success'):
                macros = macros_data['macros']
                print(f"   ✓ Macros calculados: {macros['kcal']} kcal, {macros['protein']}g proteína")
                
                print("2. Gerando plano alimentar...")
                
                # Gera plano alimentar
                meal_plan_data = {**test_data, "macros": macros}
                meal_plan_response = requests.post(
                    f"{BASE_URL}/api/generate-meal-plan",
                    json=meal_plan_data,
                    timeout=60
                )
                
                if meal_plan_response.status_code == 200:
                    meal_plan_data = meal_plan_response.json()
                    
                    if meal_plan_data.get('success'):
                        print("   ✓ Plano alimentar gerado com sucesso!")
                        
                        # Analisa uso da biblioteca
                        structured_diet = meal_plan_data.get('structured_diet', {})
                        foods_from_library = 0
                        total_foods = 0
                        
                        if 'meals' in structured_diet:
                            for meal in structured_diet['meals']:
                                if 'foods' in meal:
                                    for food in meal['foods']:
                                        total_foods += 1
                                        if food.get('from_library', False):
                                            foods_from_library += 1
                        
                        library_usage = (foods_from_library / total_foods * 100) if total_foods > 0 else 0
                        
                        print(f"   📊 Estatísticas:")
                        print(f"      - Total de alimentos: {total_foods}")
                        print(f"      - Alimentos da biblioteca: {foods_from_library}")
                        print(f"      - Uso da biblioteca: {library_usage:.1f}%")
                        
                        # Score de validação
                        validation = meal_plan_data.get('validation', {})
                        print(f"      - Score de validação: {validation.get('score', 0)}/10")
                        
                    else:
                        print(f"   ❌ Erro na geração: {meal_plan_data.get('error', 'Erro desconhecido')}")
                else:
                    print(f"   ❌ Erro HTTP {meal_plan_response.status_code}")
            else:
                print(f"   ❌ Erro no cálculo de macros: {macros_data.get('error', 'Erro desconhecido')}")
        else:
            print(f"   ❌ Erro HTTP {macros_response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Erro: {str(e)}")
    
    print()

def main():
    """Executa todos os testes"""
    print("INICIANDO TESTE COMPLETO DAS NOVAS FUNCIONALIDADES")
    print(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("Certifique-se de que o servidor Flask está rodando em http://localhost:5000")
    print()
    
    try:
        # Executa todos os testes
        test_auto_food_addition()
        test_macro_validation()
        test_dashboard()
        test_production_meal_plan()
        
        print("=" * 60)
        print("TESTE COMPLETO FINALIZADO")
        print("=" * 60)
        print("✅ Todas as funcionalidades foram testadas!")
        print()
        print("FUNCIONALIDADES IMPLEMENTADAS:")
        print("1. ✅ Teste em produção - Validação de planos alimentares reais")
        print("2. ✅ Adição automática - Serviço para adicionar novos alimentos")
        print("3. ✅ Dashboard - Relatórios e estatísticas da biblioteca")
        print("4. ✅ Validação de macros - Verificação de consistência nutricional")
        print()
        print("PRÓXIMOS PASSOS:")
        print("- Acesse http://localhost:5000/dashboard para ver o dashboard")
        print("- Teste a adição automática de alimentos")
        print("- Monitore os logs em logs/auto_food_addition.log")
        print("- Monitore os logs em logs/macro_validation.log")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Teste interrompido pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Erro fatal: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
