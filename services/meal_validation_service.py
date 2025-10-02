"""
Serviço para validação de planos alimentares gerados pela IA
"""
import re
import json
from typing import Dict, List, Tuple, Optional

class MealValidationService:
    """Serviço responsável pela validação de planos alimentares"""
    
    def __init__(self):
        self.error_margin = 50  # Margem de erro em kcal para validação total
    
    def parse_meal_plan(self, meal_plan_text: str) -> Dict:
        """
        Extrai informações estruturadas do plano alimentar retornado pela IA
        """
        try:
            # Substituir caractere problemático
            meal_plan_text = meal_plan_text.replace('•', '-')
            
            # Padrões para extrair informações
            meal_pattern = r'###\s*([A-ZÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞ][A-ZÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖØÙÚÛÜÝÞ\s]+)\s*\n(.*?)(?=\n###|$)'
            food_pattern = r'-\s*\[[^\]]*\]\s*([^-]+?)\s*-\s*kcal:\s*(\d+)'
            
            meals = {}
            meal_matches = re.findall(meal_pattern, meal_plan_text, re.DOTALL | re.IGNORECASE)
            
            for meal_name, meal_content in meal_matches:
                meal_name = meal_name.strip().title()
                
                # Extrai calorias da refeição
                meal_calories_match = re.search(r'kcal:\s*(\d+)', meal_content, re.IGNORECASE)
                meal_calories = int(meal_calories_match.group(1)) if meal_calories_match else 0
                
                # Extrai alimentos e suas calorias
                foods = []
                food_matches = re.findall(food_pattern, meal_content)
                
                for food_name, food_calories in food_matches:
                    foods.append({
                        'name': food_name.strip(),
                        'calories': int(food_calories)
                    })
                
                meals[meal_name] = {
                    'target_calories': meal_calories,
                    'foods': foods,
                    'total_food_calories': sum(food['calories'] for food in foods)
                }
            
            return meals
            
        except Exception as e:
            print(f"Erro ao fazer parse do plano alimentar: {str(e)}")
            return {}
    
    def validate_meal_calories(self, meals: Dict) -> Dict:
        """
        Valida se as calorias dos alimentos batem com as calorias propostas para cada refeição
        """
        validation_results = {
            'valid': True,
            'meal_validations': {},
            'total_validation': {},
            'errors': []
        }
        
        total_target_calories = 0
        total_food_calories = 0
        
        for meal_name, meal_data in meals.items():
            target_calories = meal_data['target_calories']
            food_calories = meal_data['total_food_calories']
            
            total_target_calories += target_calories
            total_food_calories += food_calories
            
            # Validação por refeição (margem de 50kcal)
            meal_margin = 50
            difference = abs(target_calories - food_calories)
            
            meal_valid = difference <= meal_margin
            
            validation_results['meal_validations'][meal_name] = {
                'target_calories': target_calories,
                'food_calories': food_calories,
                'difference': difference,
                'valid': meal_valid,
                'margin': meal_margin
            }
            
            if not meal_valid:
                validation_results['valid'] = False
                validation_results['errors'].append(
                    f"{meal_name}: Diferença de {difference}kcal (máximo permitido: {meal_margin}kcal)"
                )
        
        # Validação total diária
        total_difference = abs(total_target_calories - total_food_calories)
        total_valid = total_difference <= self.error_margin
        
        # Validação adicional: verifica se a soma das refeições não ultrapassa o limite
        if total_target_calories > 0:
            percentage_difference = (total_difference / total_target_calories) * 100
            if percentage_difference > 3:  # Máximo 3% de diferença
                total_valid = False
                validation_results['errors'].append(
                    f"Diferença percentual muito alta: {percentage_difference:.1f}% (máximo permitido: 3%)"
                )
        
        validation_results['total_validation'] = {
            'target_calories': total_target_calories,
            'food_calories': total_food_calories,
            'difference': total_difference,
            'valid': total_valid,
            'margin': self.error_margin
        }
        
        if not total_valid:
            validation_results['valid'] = False
            validation_results['errors'].append(
                f"Total diário: Diferença de {total_difference}kcal (máximo permitido: {self.error_margin}kcal)"
            )
        
        return validation_results
    
    def validate_meal_plan(self, meal_plan_text: str) -> Dict:
        """
        Validação completa do plano alimentar
        """
        # Faz o parse do plano alimentar
        meals = self.parse_meal_plan(meal_plan_text)
        
        if not meals:
            return {
                'valid': False,
                'error': 'Não foi possível extrair informações do plano alimentar',
                'meals': {},
                'validation_results': {}
            }
        
        # Valida as calorias
        validation_results = self.validate_meal_calories(meals)
        
        return {
            'valid': validation_results.get('valid', False),
            'meals': meals,
            'validation_results': validation_results,
            'summary': {
                'total_meals': len(meals),
                'total_target_calories': validation_results.get('total_validation', {}).get('target_calories', 0),
                'total_food_calories': validation_results.get('total_validation', {}).get('food_calories', 0),
                'total_difference': validation_results.get('total_validation', {}).get('difference', 0),
                'errors': validation_results.get('errors', [])
            }
        }
    
    def generate_validation_report(self, validation_result: Dict) -> str:
        """
        Gera um relatório de validação em formato legível
        """
        if not validation_result.get('valid', False):
            errors = validation_result.get('summary', {}).get('errors', [])
            if errors:
                return f"❌ VALIDAÇÃO FALHOU\n\nErros encontrados:\n" + "\n".join(f"• {error}" for error in errors)
            else:
                return "❌ VALIDAÇÃO FALHOU\n\nErro desconhecido na validação"
        
        summary = validation_result.get('summary', {})
        validation_results = validation_result.get('validation_results', {})
        
        report = f"""✅ VALIDAÇÃO APROVADA

📊 RESUMO DA VALIDAÇÃO:
• Total de refeições: {summary.get('total_meals', 0)}
• Calorias propostas: {summary.get('total_target_calories', 0)} kcal
• Calorias dos alimentos: {summary.get('total_food_calories', 0)} kcal
• Diferença total: {summary.get('total_difference', 0)} kcal
• Margem de erro: ±{self.error_margin} kcal

🍽️ VALIDAÇÃO POR REFEIÇÃO:
"""
        
        meal_validations = validation_results.get('meal_validations', {})
        for meal_name, meal_validation in meal_validations.items():
            status = "✅" if meal_validation.get('valid', False) else "❌"
            report += f"{status} {meal_name}: {meal_validation.get('food_calories', 0)}/{meal_validation.get('target_calories', 0)} kcal (diferença: {meal_validation.get('difference', 0)} kcal)\n"
        
        return report
