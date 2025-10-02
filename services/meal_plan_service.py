"""
Serviço para geração de planos alimentares
"""
from config import Config

class MealPlanService:
    """Serviço responsável pela geração de planos alimentares"""
    
    def __init__(self):
        self.food_suggestions = {
            'Pré-treino': [
                'Banana média (120g) - 105 kcal',
                'Aveia (30g) + Leite desnatado (200ml) - 180 kcal',
                'Pão integral (1 fatia) + Mel (1 colher) - 140 kcal',
                'Batata doce pequena (100g) - 86 kcal'
            ],
            'Café da manhã': [
                'Ovos mexidos (2 unidades) + Pão integral (2 fatias) - 320 kcal',
                'Aveia (50g) + Leite (300ml) + Frutas - 280 kcal',
                'Iogurte grego (200g) + Granola (30g) + Frutas - 250 kcal',
                'Panqueca de aveia + Mel + Frutas - 300 kcal'
            ],
            'Lanche da manhã': [
                'Iogurte natural (150g) + Frutas - 120 kcal',
                'Castanhas (15g) + Frutas - 140 kcal',
                'Queijo cottage (100g) + Frutas - 130 kcal',
                'Smoothie de frutas + Whey protein - 150 kcal'
            ],
            'Almoço': [
                'Frango grelhado (150g) + Arroz integral (80g) + Salada - 400 kcal',
                'Peixe grelhado (120g) + Batata doce (150g) + Legumes - 380 kcal',
                'Carne magra (100g) + Quinoa (60g) + Vegetais - 420 kcal',
                'Salmão (100g) + Arroz (70g) + Brócolis - 390 kcal'
            ],
            'Lanche da tarde': [
                'Whey protein (30g) + Leite (200ml) - 180 kcal',
                'Ovo cozido (2 unidades) + Vegetais - 140 kcal',
                'Atum em água (100g) + Pão integral (1 fatia) - 160 kcal',
                'Queijo cottage (150g) + Frutas - 170 kcal'
            ],
            'Jantar': [
                'Frango grelhado (120g) + Batata doce (100g) + Salada - 350 kcal',
                'Peixe assado (100g) + Arroz integral (60g) + Legumes - 320 kcal',
                'Carne magra (80g) + Quinoa (50g) + Vegetais - 340 kcal',
                'Omelete (3 ovos) + Vegetais + Azeite - 380 kcal'
            ],
            'Ceia': [
                'Caseína (30g) + Leite (200ml) - 200 kcal',
                'Queijo cottage (150g) + Castanhas (10g) - 180 kcal',
                'Iogurte grego (200g) + Mel (1 colher) - 150 kcal',
                'Ovo cozido (1 unidade) + Castanhas (15g) - 160 kcal'
            ]
        }
    
    def calculate_macro_distribution(self, macros, num_refeicoes, objetivo, cutting_agressivo):
        """Calcula a distribuição de macros por refeição baseado no objetivo e número de refeições"""
        
        calories = macros.get('calories', 2000)
        protein = macros.get('protein', 150)
        carbs = macros.get('carbs', 200)
        fat = macros.get('fat', 80)
        
        # Determina as refeições baseado no número
        refeicoes = []
        if num_refeicoes >= 7:
            refeicoes = ['Pré-treino', 'Café da manhã', 'Lanche da manhã', 'Almoço', 'Lanche da tarde', 'Jantar', 'Ceia']
        elif num_refeicoes == 6:
            refeicoes = ['Pré-treino', 'Café da manhã', 'Lanche da manhã', 'Almoço', 'Lanche da tarde', 'Jantar']
        elif num_refeicoes == 5:
            refeicoes = ['Pré-treino', 'Café da manhã', 'Almoço', 'Lanche da tarde', 'Jantar']
        elif num_refeicoes == 4:
            refeicoes = ['Pré-treino', 'Café da manhã', 'Almoço', 'Jantar']
        else:
            refeicoes = ['Café da manhã', 'Lanche da manhã', 'Almoço', 'Lanche da tarde', 'Jantar', 'Ceia']
        
        # Calcula distribuição baseada no tipo de refeição e objetivo
        meal_distribution = {}
        
        for i, refeicao in enumerate(refeicoes):
            # Distribuição base de calorias (CORRIGIDA para somar 100%)
            if refeicao == 'Pré-treino':
                cal_percent = 0.15  # 15% das calorias
                prot_percent = 0.10  # 10% da proteína
                carb_percent = 0.25  # 25% dos carboidratos
                fat_percent = 0.05   # 5% da gordura
            elif refeicao == 'Café da manhã':
                cal_percent = 0.20  # 20% das calorias
                prot_percent = 0.20  # 20% da proteína
                carb_percent = 0.20  # 20% dos carboidratos
                fat_percent = 0.15   # 15% da gordura
            elif refeicao == 'Lanche da manhã':
                cal_percent = 0.10  # 10% das calorias
                prot_percent = 0.15  # 15% da proteína
                carb_percent = 0.10  # 10% dos carboidratos
                fat_percent = 0.10   # 10% da gordura
            elif refeicao == 'Almoço':
                cal_percent = 0.25  # 25% das calorias (reduzido de 30% para 25%)
                prot_percent = 0.30  # 30% da proteína
                carb_percent = 0.25  # 25% dos carboidratos
                fat_percent = 0.25   # 25% da gordura
            elif refeicao == 'Lanche da tarde':
                cal_percent = 0.10  # 10% das calorias
                prot_percent = 0.15  # 15% da proteína
                carb_percent = 0.10  # 10% dos carboidratos
                fat_percent = 0.10   # 10% da gordura
            elif refeicao == 'Jantar':
                cal_percent = 0.20  # 20% das calorias (reduzido de 25% para 20%)
                prot_percent = 0.25  # 25% da proteína
                carb_percent = 0.20  # 20% dos carboidratos
                fat_percent = 0.25   # 25% da gordura
            elif refeicao == 'Ceia':
                cal_percent = 0.10  # 10% das calorias
                prot_percent = 0.15  # 15% da proteína
                carb_percent = 0.05  # 5% dos carboidratos
                fat_percent = 0.15   # 15% da gordura
            else:
                # Distribuição uniforme para refeições não mapeadas
                cal_percent = 1.0 / len(refeicoes)
                prot_percent = 1.0 / len(refeicoes)
                carb_percent = 1.0 / len(refeicoes)
                fat_percent = 1.0 / len(refeicoes)
            
            # Ajustes baseados no objetivo
            if objetivo == 'cutting' and cutting_agressivo:
                if refeicao in ['Pré-treino', 'Café da manhã']:
                    carb_percent *= 1.2  # Mais carboidratos no início do dia
                elif refeicao in ['Jantar', 'Ceia']:
                    carb_percent *= 0.5  # Menos carboidratos à noite
                    prot_percent *= 1.1  # Mais proteína à noite
            
            meal_distribution[refeicao] = {
                'calories': int(calories * cal_percent),
                'protein': int(protein * prot_percent),
                'carbs': int(carbs * carb_percent),
                'fat': int(fat * fat_percent)
            }
        
        # VALIDAÇÃO: Verifica se a soma das calorias das refeições bate com o total diário
        total_meal_calories = sum(meal_distribution[refeicao]['calories'] for refeicao in refeicoes)
        calorie_difference = abs(total_meal_calories - calories)
        
        if calorie_difference > 10:  # Tolerância de 10 kcal
            # Ajusta a última refeição para corrigir a diferença
            last_meal = refeicoes[-1]
            adjustment = calories - total_meal_calories
            meal_distribution[last_meal]['calories'] += adjustment
            
            print(f"⚠️ AVISO: Diferença de {calorie_difference}kcal detectada. Ajustando {last_meal} em {adjustment}kcal")
        
        return refeicoes, meal_distribution
    
    def generate_enhanced_meal_plan(self, nome, objetivo, macros, num_refeicoes, cutting_agressivo, cutting_fase, peso, altura, idade, sexo, nivel_atividade):
        """Gera um plano alimentar detalhado quando a API do Google AI não está disponível"""
        
        # Usa a nova função de distribuição de macros
        refeicoes, meal_distribution = self.calculate_macro_distribution(macros, num_refeicoes, objetivo, cutting_agressivo)
        
        calories = macros.get('calories', 2000)
        protein = macros.get('protein', 150)
        carbs = macros.get('carbs', 200)
        fat = macros.get('fat', 80)
        
        plan = f"""🍽️ PLANO ALIMENTAR PERSONALIZADO PARA {nome.upper()}

📊 RESUMO DOS OBJETIVOS:
• Nome: {nome}
• Objetivo: {objetivo.title()}
• Peso: {peso}kg | Altura: {altura}cm | Idade: {idade} anos
• Sexo: {sexo.title()} | Atividade: {nivel_atividade.title()}
• Calorias diárias: {calories} kcal
• Proteína: {protein}g | Carboidrato: {carbs}g | Gordura: {fat}g
• Número de refeições: {num_refeicoes}

{'⚠️ MODO CUTTING AGRESSIVO - FASE ' + cutting_fase.upper().replace('FASE', '') if cutting_agressivo else ''}

🍽️ DISTRIBUIÇÃO DAS REFEIÇÕES:

"""
        
        for refeicao in refeicoes:
            dist = meal_distribution[refeicao]
            suggestions = self.food_suggestions.get(refeicao, ['Alimentos serão sugeridos pela IA'])
            
            plan += f"""
{refeicao.upper()}: 
• Calorias: {dist['calories']} kcal
• Proteína: {dist['protein']}g | Carboidrato: {dist['carbs']}g | Gordura: {dist['fat']}g

Sugestões de alimentos:
"""
            for suggestion in suggestions[:2]:  # Mostra apenas 2 sugestões
                plan += f"• {suggestion}\n"
            
            plan += "\n"
        
        # Adiciona seções específicas baseadas no objetivo
        if objetivo.lower() == 'cutting':
            plan += f"""
🔥 DICAS ESPECÍFICAS PARA CUTTING:
• Mantenha a proteína alta para preservar massa muscular
• Consuma carboidratos principalmente no pré e pós-treino
• Evite alimentos processados e açúcares simples
• Beba muita água (3-4 litros por dia)
• Faça cardio moderado 3-4x por semana

"""
            if cutting_agressivo:
                plan += f"""
⚠️ CUTTING AGRESSIVO - FASE {cutting_fase.upper().replace('FASE', '')}:
• Duração máxima: 21 dias consecutivos
• Monitore sinais de fadiga excessiva
• Considere suplementação com multivitamínicos
• Evite atividades físicas muito intensas
• Retorne gradualmente ao déficit moderado após 21 dias

"""
        
        elif objetivo.lower() == 'bulking':
            plan += f"""
💪 DICAS ESPECÍFICAS PARA BULKING:
• Consuma calorias em excesso de forma gradual
• Priorize proteínas de alta qualidade
• Carboidratos complexos são fundamentais
• Não negligencie as gorduras boas
• Treine com intensidade para aproveitar o superávit

"""
        
        plan += f"""
💡 DICAS GERAIS:
• Beba pelo menos 2-3 litros de água por dia
• Faça as refeições em horários regulares
• Mastigue bem os alimentos
• Evite alimentos processados
• Consuma frutas e vegetais variados
• Monitore seu progresso semanalmente

⚠️ CONSIDERAÇÕES IMPORTANTES:
• Este plano é uma base - ajuste conforme sua resposta individual
• Consulte um nutricionista para personalização completa
• Monitore sinais de fadiga, fome excessiva ou outros sintomas
• Ajuste as quantidades conforme necessário

🔧 STATUS DA API:
A API do Google AI está temporariamente indisponível (cota excedida).
Este plano foi gerado usando nosso sistema alternativo inteligente.
Para planos ainda mais personalizados, aguarde a renovação da cota da API.
"""
        
        return plan
    
    def generate_basic_meal_plan(self, nome, objetivo, macros, num_refeicoes, cutting_agressivo, cutting_fase):
        """Gera um plano alimentar básico quando a API do Google AI não está disponível"""
        
        # Usa a nova função de distribuição de macros
        refeicoes, meal_distribution = self.calculate_macro_distribution(macros, num_refeicoes, objetivo, cutting_agressivo)
        
        calories = macros.get('calories', 2000)
        protein = macros.get('protein', 150)
        carbs = macros.get('carbs', 200)
        fat = macros.get('fat', 80)
        
        plan = f"""🍽️ PLANO ALIMENTAR PERSONALIZADO PARA {nome.upper()}

📊 RESUMO DOS OBJETIVOS:
• Objetivo: {objetivo.title()}
• Calorias diárias: {calories} kcal
• Proteína: {protein}g | Carboidrato: {carbs}g | Gordura: {fat}g
• Número de refeições: {num_refeicoes}

{'⚠️ MODO CUTTING AGRESSIVO - FASE ' + cutting_fase.upper().replace('FASE', '') if cutting_agressivo else ''}

🍽️ DISTRIBUIÇÃO DAS REFEIÇÕES:

"""
        
        for refeicao in refeicoes:
            dist = meal_distribution[refeicao]
            
            plan += f"""
{refeicao.upper()}: 
• Calorias: {dist['calories']} kcal
• Proteína: {dist['protein']}g | Carboidrato: {dist['carbs']}g | Gordura: {dist['fat']}g
• Sugestões de alimentos serão geradas pela IA
• Foque em alimentos ricos em proteína se for almoço/jantar
• Carboidratos simples para pré-treino
• Proteína + gordura para ceia

"""
        
        plan += f"""
💡 DICAS PRÁTICAS:
• Beba pelo menos 2-3 litros de água por dia
• Faça as refeições em horários regulares
• Mastigue bem os alimentos
• Evite alimentos processados
• Consuma frutas e vegetais variados

⚠️ CONSIDERAÇÕES ESPECIAIS:
• Este é um plano básico gerado automaticamente
• Consulte um nutricionista para personalização completa
• Ajuste as quantidades conforme sua resposta individual
• Monitore seu progresso e ajuste conforme necessário

🔧 CONFIGURAÇÃO DA API:
Para receber um plano mais detalhado e personalizado, configure sua API key do Google AI Studio:
1. Acesse: https://aistudio.google.com/api-keys
2. Crie uma API key
3. Configure a variável de ambiente GOOGLE_AI_API_KEY
"""
        
        return plan
