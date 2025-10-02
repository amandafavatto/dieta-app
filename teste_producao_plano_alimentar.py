#!/usr/bin/env python3
"""
Teste em Produção - Geração de Plano Alimentar
Valida o funcionamento atual do sistema com dados reais
"""

import requests
import json
import sys
from datetime import datetime

# Configuração do servidor
BASE_URL = "http://localhost:5000"

def test_meal_plan_generation():
    """Testa a geração de plano alimentar com dados reais"""
    
    print("=" * 60)
    print("TESTE EM PRODUÇÃO - GERAÇÃO DE PLANO ALIMENTAR")
    print("=" * 60)
    print(f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print()
    
    # Dados de teste realistas
    test_cases = [
        {
            "nome": "João Silva",
            "idade": 28,
            "peso": 75.0,
            "altura": 175.0,
            "sexo": "masculino",
            "nivel_atividade": "moderado",
            "objetivo": "perda_peso",
            "num_refeicoes": 5,
            "cutting_agressivo": False,
            "restricoes": ["lactose"]
        },
        {
            "nome": "Maria Santos",
            "idade": 32,
            "peso": 65.0,
            "altura": 165.0,
            "sexo": "feminino",
            "nivel_atividade": "alto",
            "objetivo": "ganho_massa",
            "num_refeicoes": 6,
            "cutting_agressivo": False,
            "restricoes": ["gluten"]
        },
        {
            "nome": "Carlos Oliveira",
            "idade": 45,
            "peso": 85.0,
            "altura": 180.0,
            "sexo": "masculino",
            "nivel_atividade": "baixo",
            "objetivo": "perda_peso",
            "num_refeicoes": 4,
            "cutting_agressivo": True,
            "restricoes": []
        }
    ]
    
    results = []
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"TESTE {i}: {test_case['nome']}")
        print("-" * 40)
        
        try:
            # Testa o cálculo de macros primeiro
            print("1. Calculando macros...")
            macros_response = requests.post(
                f"{BASE_URL}/api/calculate-macros",
                json=test_case,
                timeout=30
            )
            
            if macros_response.status_code == 200:
                macros_data = macros_response.json()
                if macros_data.get('success'):
                    macros = macros_data['macros']
                    print(f"   ✓ Macros calculados: {macros['kcal']} kcal, {macros['protein']}g proteína")
                    
                    # Agora testa a geração do plano alimentar
                    print("2. Gerando plano alimentar...")
                    
                    meal_plan_data = {
                        **test_case,
                        "macros": macros
                    }
                    
                    meal_plan_response = requests.post(
                        f"{BASE_URL}/api/generate-meal-plan",
                        json=meal_plan_data,
                        timeout=60
                    )
                    
                    if meal_plan_response.status_code == 200:
                        meal_plan_data = meal_plan_response.json()
                        
                        if meal_plan_data.get('success'):
                            print("   ✓ Plano alimentar gerado com sucesso!")
                            
                            # Analisa o plano gerado
                            meal_plan = meal_plan_data.get('meal_plan', '')
                            structured_diet = meal_plan_data.get('structured_diet', {})
                            validation = meal_plan_data.get('validation', {})
                            
                            # Conta alimentos da biblioteca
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
                            
                            result = {
                                'test_case': test_case['nome'],
                                'success': True,
                                'macros_calculated': True,
                                'meal_plan_generated': True,
                                'total_foods': total_foods,
                                'foods_from_library': foods_from_library,
                                'library_usage_percentage': round(library_usage, 2),
                                'validation_score': validation.get('score', 0),
                                'api_status': meal_plan_data.get('api_status', 'unknown')
                            }
                            
                            print(f"   📊 Estatísticas:")
                            print(f"      - Total de alimentos: {total_foods}")
                            print(f"      - Alimentos da biblioteca: {foods_from_library}")
                            print(f"      - Uso da biblioteca: {library_usage:.1f}%")
                            print(f"      - Score de validação: {validation.get('score', 0)}/10")
                            
                            # Mostra algumas refeições como exemplo
                            if 'meals' in structured_diet and structured_diet['meals']:
                                print(f"   🍽️  Exemplo de refeição:")
                                first_meal = structured_diet['meals'][0]
                                print(f"      {first_meal.get('name', 'Refeição')}:")
                                if 'foods' in first_meal:
                                    for food in first_meal['foods'][:3]:  # Mostra apenas os 3 primeiros
                                        library_indicator = "📚" if food.get('from_library') else "🆕"
                                        print(f"        {library_indicator} {food.get('name', 'Alimento')}")
                            
                        else:
                            print(f"   ❌ Erro na geração: {meal_plan_data.get('error', 'Erro desconhecido')}")
                            result = {
                                'test_case': test_case['nome'],
                                'success': False,
                                'error': meal_plan_data.get('error', 'Erro desconhecido')
                            }
                    else:
                        print(f"   ❌ Erro HTTP {meal_plan_response.status_code}")
                        result = {
                            'test_case': test_case['nome'],
                            'success': False,
                            'error': f"HTTP {meal_plan_response.status_code}"
                        }
                else:
                    print(f"   ❌ Erro no cálculo de macros: {macros_data.get('error', 'Erro desconhecido')}")
                    result = {
                        'test_case': test_case['nome'],
                        'success': False,
                        'error': f"Erro macros: {macros_data.get('error', 'Erro desconhecido')}"
                    }
            else:
                print(f"   ❌ Erro HTTP {macros_response.status_code}")
                result = {
                    'test_case': test_case['nome'],
                    'success': False,
                    'error': f"HTTP {macros_response.status_code}"
                }
                
        except requests.exceptions.Timeout:
            print("   ⏰ Timeout na requisição")
            result = {
                'test_case': test_case['nome'],
                'success': False,
                'error': 'Timeout'
            }
        except requests.exceptions.ConnectionError:
            print("   🔌 Erro de conexão - servidor não está rodando?")
            result = {
                'test_case': test_case['nome'],
                'success': False,
                'error': 'Servidor não disponível'
            }
        except Exception as e:
            print(f"   ❌ Erro inesperado: {str(e)}")
            result = {
                'test_case': test_case['nome'],
                'success': False,
                'error': str(e)
            }
        
        results.append(result)
        print()
    
    # Relatório final
    print("=" * 60)
    print("RELATÓRIO FINAL")
    print("=" * 60)
    
    successful_tests = [r for r in results if r.get('success', False)]
    failed_tests = [r for r in results if not r.get('success', False)]
    
    print(f"Total de testes: {len(results)}")
    print(f"Sucessos: {len(successful_tests)}")
    print(f"Falhas: {len(failed_tests)}")
    print()
    
    if successful_tests:
        print("TESTES BEM-SUCEDIDOS:")
        for result in successful_tests:
            print(f"✓ {result['test_case']}")
            if 'library_usage_percentage' in result:
                print(f"  - Uso da biblioteca: {result['library_usage_percentage']}%")
            if 'validation_score' in result:
                print(f"  - Score de validação: {result['validation_score']}/10")
        print()
    
    if failed_tests:
        print("TESTES COM FALHA:")
        for result in failed_tests:
            print(f"❌ {result['test_case']}: {result.get('error', 'Erro desconhecido')}")
        print()
    
    # Estatísticas gerais
    if successful_tests:
        avg_library_usage = sum(r.get('library_usage_percentage', 0) for r in successful_tests) / len(successful_tests)
        avg_validation_score = sum(r.get('validation_score', 0) for r in successful_tests) / len(successful_tests)
        
        print("ESTATÍSTICAS GERAIS:")
        print(f"- Uso médio da biblioteca: {avg_library_usage:.1f}%")
        print(f"- Score médio de validação: {avg_validation_score:.1f}/10")
    
    # Salva o relatório
    report_filename = f"relatorio_teste_producao_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(report_filename, 'w', encoding='utf-8') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'total_tests': len(results),
            'successful_tests': len(successful_tests),
            'failed_tests': len(failed_tests),
            'results': results,
            'statistics': {
                'avg_library_usage': avg_library_usage if successful_tests else 0,
                'avg_validation_score': avg_validation_score if successful_tests else 0
            }
        }, f, indent=2, ensure_ascii=False)
    
    print(f"\n📄 Relatório salvo em: {report_filename}")
    
    return len(successful_tests) == len(results)

if __name__ == "__main__":
    print("Iniciando teste em produção...")
    print("Certifique-se de que o servidor Flask está rodando em http://localhost:5000")
    print()
    
    try:
        success = test_meal_plan_generation()
        if success:
            print("\n🎉 Todos os testes passaram!")
            sys.exit(0)
        else:
            print("\n⚠️  Alguns testes falharam. Verifique o relatório.")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⏹️  Teste interrompido pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Erro fatal: {str(e)}")
        sys.exit(1)
