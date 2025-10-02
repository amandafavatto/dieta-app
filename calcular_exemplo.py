from models.macro_calculator import MacroCalculator
from services.meal_plan_service import MealPlanService

# Dados do exemplo
nome = 'Amanda Barros'
sexo = 'feminino'
idade = 29
altura = 170
peso = 75
nivel_atividade = 'leve'
objetivo = 'cutting'
nivel_esforco = 'medio'
num_refeicoes = 6

# Calcula macros
calc = MacroCalculator()
tmb = calc.calculate_tmb(peso, altura, idade, sexo)
tdee = calc.calculate_tdee(tmb, nivel_atividade)
total_calories = calc.adjust_calories_for_goal(tdee, objetivo, nivel_atividade, False, 'fase1')
macros = calc.calculate_macros_for_calories(total_calories, peso, False, 'fase1')

print('=== DADOS CALCULADOS ===')
print(f'TMB: {round(tmb)} kcal')
print(f'TDEE: {round(tdee)} kcal')
print(f'Calorias totais: {macros["calories"]} kcal')
print(f'Proteína: {macros["protein"]}g')
print(f'Carboidrato: {macros["carbs"]}g')
print(f'Gordura: {macros["fat"]}g')

# Calcula distribuição por refeição
meal_service = MealPlanService()
refeicoes, meal_distribution = meal_service.calculate_macro_distribution(macros, num_refeicoes, objetivo, False)

print('\n=== DISTRIBUIÇÃO POR REFEIÇÃO ===')
for refeicao in refeicoes:
    dist = meal_distribution[refeicao]
    print(f'{refeicao}:')
    print(f'- Calorias: {dist["calories"]} kcal')
    print(f'- Proteína: {dist["protein"]}g')
    print(f'- Carboidrato: {dist["carbs"]}g')
    print(f'- Gordura: {dist["fat"]}g')
    print()

# Mostra o prompt que seria enviado para a Gemini
meal_distribution_text = ""
for refeicao in refeicoes:
    dist = meal_distribution[refeicao]
    meal_distribution_text += f"""
{refeicao}:
- Calorias: {dist['calories']} kcal
- Proteína: {dist['protein']}g
- Carboidrato: {dist['carbs']}g
- Gordura: {dist['fat']}g
"""

prompt = f"""
Crie um plano alimentar para {nome} seguindo EXATAMENTE o formato especificado.

DADOS DO USUÁRIO:
- Objetivo: {objetivo}
- Peso: {peso}kg | Altura: {altura}cm | Idade: {idade} anos
- Sexo: {sexo} | Atividade: {nivel_atividade}
- Número de refeições: {num_refeicoes}
- Cutting agressivo: {'Sim' if False else 'Não'}

MACROS DIÁRIOS TOTAIS:
- Calorias: {macros.get('calories', 0)} kcal
- Proteína: {macros.get('protein', 0)}g
- Carboidrato: {macros.get('carbs', 0)}g
- Gordura: {macros.get('fat', 0)}g

DISTRIBUIÇÃO POR REFEIÇÃO (USE EXATAMENTE ESTES VALORES):
{meal_distribution_text}

IMPORTANTE: 
- As calorias dos alimentos de cada refeição DEVEM somar exatamente as calorias da refeição
- Use apenas alimentos comuns no Brasil
- Especifique quantidades exatas em gramas/ml
- Retorne APENAS o plano alimentar no formato especificado"""

print('\n=== PROMPT ENVIADO PARA A GEMINI ===')
print(prompt)
