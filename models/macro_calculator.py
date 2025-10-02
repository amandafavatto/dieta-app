"""
Classe MacroCalculator - Calcula macros e distribui refeições
"""
from datetime import datetime, date, timedelta

class MacroCalculator:
    def __init__(self):
        self.activity_factors = {
            'sedentario': 1.2,
            'leve': 1.375,
            'moderado': 1.55,
            'intenso': 1.725,
            'muito_intenso': 1.9
        }
        self.cutting_deficits = {
            'sedentario': 0.30,
            'leve': 0.22,
            'moderado': 0.25,
            'intenso': 0.30,
            'muito_intenso': 0.30
        }

    # ---------- Cálculos básicos ----------
    def calculate_tmb(self, peso, altura, idade, sexo):
        if sexo.lower() == 'masculino':
            return 10 * peso + 6.25 * altura - 5 * idade + 5
        else:
            return 10 * peso + 6.25 * altura - 5 * idade - 161

    def calculate_tdee(self, tmb, nivel_atividade):
        factor = self.activity_factors.get(nivel_atividade, 1.2)
        return tmb * factor

    def adjust_calories_for_goal(self, tdee, objetivo, nivel_atividade='moderado', cutting_agressivo=False, cutting_fase=None):
        if objetivo == 'cutting':
            if cutting_agressivo:
                # Cutting agressivo: 5 fases progressivas de cutting
                if cutting_fase == 'fase1':
                    deficit = 0.17  # 17% - FASE 1 (primeiros 10 dias)
                elif cutting_fase == 'fase2':
                    deficit = 0.25  # 25% - FASE 2 (11 a 20 dias)
                elif cutting_fase == 'fase3':
                    deficit = 0.29  # 29% - FASE 3 (21 a 30 dias)
                elif cutting_fase == 'fase4':
                    deficit = 0.35  # 35% - FASE 4 (31 a 40 dias)
                elif cutting_fase == 'fase5':
                    deficit = 0.37  # 37% - FASE 5 (41 a 50 dias)
                else:
                    deficit = 0.17  # Default para fase 1
            else:
                deficit = self.cutting_deficits.get(nivel_atividade, 0.25)
            return tdee * (1 - deficit)
        elif objetivo == 'bulking':
            return tdee * 1.1
        else:
            return tdee

    # ---------- Cálculo de macros baseado em calorias específicas ----------
    def calculate_macros_for_calories(self, total_calories, peso, cutting_agressivo=False, cutting_fase=None):
        """Calcula macros baseado em um número específico de calorias"""
        if cutting_agressivo:
            # Ajusta macros baseado na fase do cutting agressivo (5 fases progressivas)
            if cutting_fase == 'fase1':
                protein_grams = peso * 2.0  # Proteína moderada
                carbs_grams = peso * 2.5   # Carboidratos moderados
                fat_grams = peso * 0.8     # Gordura moderada
            elif cutting_fase == 'fase2':
                protein_grams = peso * 2.1  # Proteína ligeiramente aumentada
                carbs_grams = peso * 2.3   # Carboidratos ligeiramente reduzidos
                fat_grams = peso * 0.75    # Gordura ligeiramente reduzida
            elif cutting_fase == 'fase3':
                protein_grams = peso * 2.2  # Proteína aumentada
                carbs_grams = peso * 2.0   # Carboidratos reduzidos
                fat_grams = peso * 0.7     # Gordura reduzida
            elif cutting_fase == 'fase4':
                protein_grams = peso * 2.3  # Proteína alta
                carbs_grams = peso * 1.8   # Carboidratos baixos
                fat_grams = peso * 0.65    # Gordura baixa
            elif cutting_fase == 'fase5':
                protein_grams = peso * 2.4  # Proteína muito alta
                carbs_grams = peso * 1.6   # Carboidratos muito baixos
                fat_grams = peso * 0.6     # Gordura muito baixa
            else:
                # Default para fase 1
                protein_grams = peso * 2.0
                carbs_grams = peso * 2.5
                fat_grams = peso * 0.8
        else:
            protein_grams = peso * 1.9
            carbs_grams = peso * 3.0
            fat_grams = peso * 0.8
        
        # Calcula calorias dos macros calculados
        calculated_calories = protein_grams * 4 + carbs_grams * 4 + fat_grams * 9
        
        # Ajusta proporcionalmente para atingir o total de calorias desejado
        if calculated_calories > 0:
            ratio = total_calories / calculated_calories
            protein_grams *= ratio
            carbs_grams *= ratio
            fat_grams *= ratio
        
        return {
            'protein': round(protein_grams, 1),
            'carbs': round(carbs_grams, 1),
            'fat': round(fat_grams, 1),
            'calories': round(total_calories)
        }

    # ---------- Cálculo de macros ----------
    def calculate_macros(self, peso, objetivo, nivel_esforco='medio', cutting_agressivo=False):
        if objetivo == 'cutting':
            protein_grams = peso * 1.9
            # Para cutting agressivo, reduz carboidratos e aumenta proteína
            if cutting_agressivo:
                protein_grams = peso * 2.2  # Mais proteína para preservar massa muscular
                carbs_grams = peso * 2.0   # Menos carboidratos
                fat_grams = peso * 0.7     # Menos gordura
            else:
                carbs_grams = peso * 3.0
                fat_grams = peso * 0.8
        elif objetivo == 'bulking':
            protein_grams = peso * 2.0
            fat_grams = peso * 0.9
            carbs_grams = peso * (7.0 if nivel_esforco == 'alto' else 4.0)
        else:
            protein_grams = peso * 1.8
            carbs_grams = peso * 3.5
            fat_grams = peso * 0.85

        total_calories = protein_grams * 4 + carbs_grams * 4 + fat_grams * 9
        return {
            'protein': round(protein_grams, 1),
            'carbs': round(carbs_grams, 1),
            'fat': round(fat_grams, 1),
            'calories': round(total_calories)
        }

    # ---------- Distribuição de refeições (ordem fixa) ----------
    def distribute_meals(self, macros, horario_acordar, horario_treino, horario_dormir="23:00", num_refeicoes=6):
        # Ordem fixa das refeições conforme especificado pelo usuário
        fixed_order = [
            ('pre_treino', '⚡ Pré-treino'),
            ('cafe_manha', '☀️ Café da manhã'),
            ('lanche_manha', '🥪 Lanche da manhã'),
            ('almoco', '🍽️ Almoço'),
            ('lanche_tarde', '🥤 Lanche da tarde'),
            ('jantar', '🌙 Jantar'),
            ('ceia', '🌃 Ceia')
        ]
        
        # Validação e seleção das refeições baseada no número específico
        try:
            n_refeicoes = int(num_refeicoes)
        except:
            n_refeicoes = 6
        
        # Distribuição específica conforme solicitado:
        # 7 = Pré treino, café da manhã, lanche da manhã, almoço, lanche da tarde, jantar e ceia
        # 6 = Pré treino, café da manhã, lanche da manhã, almoço, lanche da tarde e jantar
        # 5 = Pré treino, café da manhã, almoço, lanche da tarde e jantar 
        # 4 = Pré treino, café da manhã, almoço e jantar
        
        if n_refeicoes == 7:
            # Todas as refeições: Pré treino, café da manhã, lanche da manhã, almoço, lanche da tarde, jantar e ceia
            selected_meals = fixed_order[:7]
        elif n_refeicoes == 6:
            # Pré treino, café da manhã, lanche da manhã, almoço, lanche da tarde e jantar
            selected_meals = fixed_order[:6]
        elif n_refeicoes == 5:
            # Pré treino, café da manhã, almoço, lanche da tarde e jantar
            selected_meals = [fixed_order[0], fixed_order[1], fixed_order[3], fixed_order[4], fixed_order[5]]
        elif n_refeicoes == 4:
            # Pré treino, café da manhã, almoço e jantar
            selected_meals = [fixed_order[0], fixed_order[1], fixed_order[3], fixed_order[5]]
        else:
            # Default para 6 refeições se número inválido
            selected_meals = fixed_order[:6]
        
        # Converte para o formato esperado pela distribuição de macros
        out = []
        for meal_type, title in selected_meals:
            meal_data = {
                'title': title,
                'type': meal_type,
                'time': '--:--'  # Sem horários específicos
            }
            
            # Adiciona instrução especial para pré-treino
            if meal_type == 'pre_treino':
                meal_data['instruction'] = 'Não consumir em dias sem treino'
            
            out.append(meal_data)
        
        # Distribui macros proporcionalmente entre todas as refeições geradas
        distributed = self.distribute_macros_proportionally(macros, out)
        return distributed

    # ---------- Distribuição proporcional de macros ----------
    def distribute_macros_proportionally(self, total_macros, meal_schedule):
        # Determina o número de refeições para aplicar as regras corretas
        num_refeicoes = len(meal_schedule)
        
        # Distribuição de calorias por porcentagem conforme especificado
        calorie_percentages = self._get_calorie_percentages(num_refeicoes)
        
        # Distribui calorias primeiro baseado nas porcentagens
        distributed = []
        for meal in meal_schedule:
            meal_type = meal['type']
            calorie_percentage = calorie_percentages.get(meal_type, 0.1)  # Default 10% se não encontrado
            
            meal_calories = total_macros['calories'] * calorie_percentage
            
            # Calcula macros baseado nas regras específicas por tipo de refeição
            meal_macros = self._calculate_meal_macros(meal_type, meal_calories, total_macros)
            
            meal_data = {
                'title': meal.get('title', meal['type']),
                'type': meal['type'],
                'time': meal['time'],
                'protein': round(max(0.1, meal_macros['protein']), 1),
                'carbs': round(max(0.1, meal_macros['carbs']), 1),
                'fat': round(max(0.1, meal_macros['fat']), 1),
                'calories': round(max(10, meal_calories)),
                'calorie_percentage': round(calorie_percentage * 100, 1)
            }
            
            # Preserva instruções especiais se existirem
            if 'instruction' in meal:
                meal_data['instruction'] = meal['instruction']
            
            distributed.append(meal_data)

        # Ajuste por arredondamento na última refeição (pequena correção para bater totals)
        if distributed:
            total_dist = {
                'protein': sum(m['protein'] for m in distributed),
                'carbs': sum(m['carbs'] for m in distributed),
                'fat': sum(m['fat'] for m in distributed),
                'calories': sum(m['calories'] for m in distributed)
            }
            last = distributed[-1]
            for key in ('protein', 'carbs', 'fat', 'calories'):
                diff = total_macros.get(key, 0) - total_dist.get(key, 0)
                if key == 'calories':
                    last[key] = round(max(0, last[key] + diff))
                else:
                    last[key] = round(max(0.1, last[key] + diff), 1)

        return distributed
    
    def _get_calorie_percentages(self, num_refeicoes):
        """Retorna as porcentagens de calorias baseado no número de refeições"""
        if num_refeicoes == 7:
            return {
                'pre_treino': 0.15,    # 15%
                'cafe_manha': 0.15,     # 15%
                'lanche_manha': 0.10,   # 10%
                'almoco': 0.20,         # 20%
                'lanche_tarde': 0.10,   # 10%
                'jantar': 0.20,         # 20%
                'ceia': 0.10            # 10%
            }
        elif num_refeicoes == 6:
            return {
                'pre_treino': 0.13,    # 13%
                'cafe_manha': 0.23,     # 15%
                'lanche_manha': 0.07,   # 10%
                'almoco': 0.25,         # 25%
                'lanche_tarde': 0.07,   # 10%
                'jantar': 0.25          # 25%
            }
        elif num_refeicoes == 5:
            return {
                'pre_treino': 0.15,    # 15%
                'cafe_manha': 0.15,     # 15%
                'almoco': 0.30,         # 30%
                'lanche_tarde': 0.10,   # 10%
                'jantar': 0.30          # 30%
            }
        elif num_refeicoes == 4:
            return {
                'pre_treino': 0.15,    # 15%
                'cafe_manha': 0.25,     # 25%
                'almoco': 0.30,         # 30%
                'jantar': 0.30          # 30%
            }
        else:
            # Default para 6 refeições
            return {
                'pre_treino': 0.15,
                'cafe_manha': 0.15,
                'lanche_manha': 0.10,
                'almoco': 0.25,
                'lanche_tarde': 0.10,
                'jantar': 0.25
            }
    
    def _calculate_meal_macros(self, meal_type, meal_calories, total_macros):
        """Calcula os macros específicos para cada tipo de refeição baseado nas regras"""
        
        # Regras específicas por tipo de refeição
        if meal_type == 'pre_treino':
            # Pré-treino: apenas carboidrato
            carbs_grams = meal_calories / 4  # 4 cal/g de carboidrato
            calculated_calories = carbs_grams * 4
            return {
                'protein': 0.1,  # Mínimo para evitar erro
                'carbs': carbs_grams,
                'fat': 0.1,      # Mínimo para evitar erro
                'calories': calculated_calories
            }
        
        elif meal_type == 'ceia':
            # Ceia: foco em proteína
            protein_grams = meal_calories * 0.6 / 4  # 60% das calorias em proteína
            fat_grams = meal_calories * 0.4 / 9     # 40% das calorias em gordura
            calculated_calories = protein_grams * 4 + fat_grams * 9
            return {
                'protein': protein_grams,
                'carbs': 0.1,    # Mínimo para evitar erro
                'fat': fat_grams,
                'calories': calculated_calories
            }
        
        elif meal_type in ['almoco', 'jantar']:
            # Almoço e Jantar: mesma proporção, foco em proteína
            protein_grams = meal_calories * 0.35 / 4  # 35% das calorias em proteína
            carbs_grams = meal_calories * 0.45 / 4   # 45% das calorias em carboidrato
            fat_grams = meal_calories * 0.20 / 9     # 20% das calorias em gordura
            calculated_calories = protein_grams * 4 + carbs_grams * 4 + fat_grams * 9
            return {
                'protein': protein_grams,
                'carbs': carbs_grams,
                'fat': fat_grams,
                'calories': calculated_calories
            }
        
        elif meal_type == 'cafe_manha':
            # Café da manhã: equilíbrio com foco em proteína
            protein_grams = meal_calories * 0.30 / 4  # 30% das calorias em proteína
            carbs_grams = meal_calories * 0.50 / 4   # 50% das calorias em carboidrato
            fat_grams = meal_calories * 0.20 / 9     # 20% das calorias em gordura
            calculated_calories = protein_grams * 4 + carbs_grams * 4 + fat_grams * 9
            return {
                'protein': protein_grams,
                'carbs': carbs_grams,
                'fat': fat_grams,
                'calories': calculated_calories
            }
        
        else:
            # Lanches: distribuição equilibrada
            protein_grams = meal_calories * 0.25 / 4  # 25% das calorias em proteína
            carbs_grams = meal_calories * 0.55 / 4   # 55% das calorias em carboidrato
            fat_grams = meal_calories * 0.20 / 9     # 20% das calorias em gordura
            calculated_calories = protein_grams * 4 + carbs_grams * 4 + fat_grams * 9
            return {
                'protein': protein_grams,
                'carbs': carbs_grams,
                'fat': fat_grams,
                'calories': calculated_calories
            }

    # ---------- Cálculo de IMC e análise de peso ideal ----------
    def calculate_bmi(self, peso, altura):
        """Calcula o IMC (Índice de Massa Corporal)"""
        altura_m = altura / 100  # Converte cm para metros
        return peso / (altura_m ** 2)
    
    def get_ideal_weight_range(self, altura):
        """Retorna a faixa de peso ideal baseada na altura"""
        altura_m = altura / 100
        # IMC ideal entre 18.5 e 24.9
        peso_min = 18.5 * (altura_m ** 2)
        peso_max = 24.9 * (altura_m ** 2)
        return {
            'min': round(peso_min, 1),
            'max': round(peso_max, 1)
        }
    
    def analyze_weight_goal(self, peso_atual, objetivo_peso, altura):
        """Analisa se o objetivo de peso está dentro da faixa ideal"""
        if not objetivo_peso:
            return None
            
        ideal_range = self.get_ideal_weight_range(altura)
        bmi_atual = self.calculate_bmi(peso_atual, altura)
        bmi_objetivo = self.calculate_bmi(objetivo_peso, altura)
        
        # Determina categoria do IMC
        def get_bmi_category(bmi):
            if bmi < 18.5:
                return "Abaixo do peso"
            elif bmi < 25:
                return "Peso normal"
            elif bmi < 30:
                return "Sobrepeso"
            elif bmi < 35:
                return "Obesidade grau I"
            elif bmi < 40:
                return "Obesidade grau II"
            else:
                return "Obesidade grau III"
        
        categoria_atual = get_bmi_category(bmi_atual)
        categoria_objetivo = get_bmi_category(bmi_objetivo)
        
        # Verifica se está na faixa ideal
        is_ideal = ideal_range['min'] <= objetivo_peso <= ideal_range['max']
        
        return {
            'bmi_atual': round(bmi_atual, 1),
            'bmi_objetivo': round(bmi_objetivo, 1),
            'categoria_atual': categoria_atual,
            'categoria_objetivo': categoria_objetivo,
            'ideal_range': ideal_range,
            'is_ideal': is_ideal,
            'peso_atual': peso_atual,
            'objetivo_peso': objetivo_peso
        }

    # ---------- Validação horário de dormir ----------
    def validate_sleep_time(self, horario_dormir, meal_schedule):
        if not horario_dormir or not meal_schedule:
            return {'valid': True, 'message': ''}
        
        # Como agora não temos horários específicos, sempre retorna válido
        # A validação de horário não se aplica mais com a ordem fixa
        return {'valid': True, 'message': ''}
