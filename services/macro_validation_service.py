"""
Serviço de Validação de Macros para Novos Alimentos
Responsável por validar se as informações nutricionais dos novos alimentos são consistentes
"""

import json
import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime

class MacroValidationService:
    """Serviço para validação de macros de novos alimentos"""
    
    def __init__(self):
        self.validation_rules = self._load_validation_rules()
        self.log_file = "logs/macro_validation.log"
        
        # Cria o diretório de logs se não existir
        import os
        os.makedirs("logs", exist_ok=True)
    
    def _load_validation_rules(self) -> Dict:
        """Carrega regras de validação para diferentes tipos de alimentos"""
        return {
            'protein_ranges': {
                'carnes': (15, 30),      # Carnes: 15-30g por 100g
                'peixes': (18, 25),      # Peixes: 18-25g por 100g
                'aves': (20, 28),        # Aves: 20-28g por 100g
                'ovos': (12, 15),        # Ovos: 12-15g por 100g
                'laticinios': (3, 35),   # Laticínios: 3-35g por 100g
                'leguminosas': (6, 25),  # Leguminosas: 6-25g por 100g
                'cereais': (2, 15),      # Cereais: 2-15g por 100g
                'frutas': (0.5, 3),      # Frutas: 0.5-3g por 100g
                'vegetais': (1, 5),       # Vegetais: 1-5g por 100g
                'default': (0, 50)       # Padrão: 0-50g por 100g
            },
            'carb_ranges': {
                'carnes': (0, 2),        # Carnes: 0-2g por 100g
                'peixes': (0, 1),        # Peixes: 0-1g por 100g
                'aves': (0, 1),          # Aves: 0-1g por 100g
                'ovos': (0.5, 1.5),      # Ovos: 0.5-1.5g por 100g
                'laticinios': (0, 15),    # Laticínios: 0-15g por 100g
                'leguminosas': (15, 60),  # Leguminosas: 15-60g por 100g
                'cereais': (60, 85),     # Cereais: 60-85g por 100g
                'frutas': (8, 25),       # Frutas: 8-25g por 100g
                'vegetais': (2, 15),     # Vegetais: 2-15g por 100g
                'default': (0, 100)      # Padrão: 0-100g por 100g
            },
            'fat_ranges': {
                'carnes': (3, 25),       # Carnes: 3-25g por 100g
                'peixes': (1, 15),       # Peixes: 1-15g por 100g
                'aves': (1, 15),         # Aves: 1-15g por 100g
                'ovos': (9, 12),        # Ovos: 9-12g por 100g
                'laticinios': (0, 35),   # Laticínios: 0-35g por 100g
                'leguminosas': (1, 10),  # Leguminosas: 1-10g por 100g
                'cereais': (0.5, 5),    # Cereais: 0.5-5g por 100g
                'frutas': (0.1, 1),     # Frutas: 0.1-1g por 100g
                'vegetais': (0.1, 2),   # Vegetais: 0.1-2g por 100g
                'default': (0, 50)      # Padrão: 0-50g por 100g
            },
            'kcal_ranges': {
                'carnes': (100, 300),     # Carnes: 100-300 kcal por 100g
                'peixes': (80, 200),     # Peixes: 80-200 kcal por 100g
                'aves': (100, 250),      # Aves: 100-250 kcal por 100g
                'ovos': (140, 160),      # Ovos: 140-160 kcal por 100g
                'laticinios': (30, 400), # Laticínios: 30-400 kcal por 100g
                'leguminosas': (200, 350), # Leguminosas: 200-350 kcal por 100g
                'cereais': (300, 400),  # Cereais: 300-400 kcal por 100g
                'frutas': (30, 100),    # Frutas: 30-100 kcal por 100g
                'vegetais': (10, 50),   # Vegetais: 10-50 kcal por 100g
                'default': (0, 500)     # Padrão: 0-500 kcal por 100g
            }
        }
    
    def log_message(self, message: str, level: str = "INFO"):
        """Registra mensagem no log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_entry)
        except Exception as e:
            print(f"Erro ao escrever no log: {e}")
    
    def classify_food_type(self, food_name: str) -> str:
        """
        Classifica o tipo de alimento baseado no nome
        """
        food_name_lower = food_name.lower()
        
        # Palavras-chave para cada categoria
        categories = {
            'carnes': ['carne', 'bife', 'contra-filé', 'picanha', 'alcatra', 'maminha', 'costela', 'linguiça', 'salsicha', 'hambúrguer'],
            'peixes': ['peixe', 'salmão', 'atum', 'tilápia', 'bacalhau', 'sardinha', 'cavala', 'pescada', 'merluza', 'linguado'],
            'aves': ['frango', 'galinha', 'peru', 'patinho', 'peito', 'coxa', 'asa', 'pernil'],
            'ovos': ['ovo', 'ovos'],
            'laticinios': ['leite', 'queijo', 'iogurte', 'requeijão', 'manteiga', 'creme', 'coalhada', 'ricota', 'cottage'],
            'leguminosas': ['feijão', 'lentilha', 'grão-de-bico', 'ervilha', 'soja', 'amendoim', 'castanha', 'nozes'],
            'cereais': ['arroz', 'macarrão', 'pão', 'aveia', 'quinoa', 'cevada', 'trigo', 'milho', 'farinha'],
            'frutas': ['maçã', 'banana', 'laranja', 'uva', 'morango', 'abacaxi', 'manga', 'pera', 'kiwi', 'melão'],
            'vegetais': ['alface', 'tomate', 'cenoura', 'brócolis', 'couve', 'espinafre', 'abobrinha', 'berinjela', 'pimentão']
        }
        
        for category, keywords in categories.items():
            for keyword in keywords:
                if keyword in food_name_lower:
                    return category
        
        return 'default'
    
    def validate_macro_ranges(self, food_name: str, nutrition_data: Dict) -> Dict:
        """
        Valida se os macros estão dentro das faixas esperadas para o tipo de alimento
        """
        self.log_message(f"Validando macros para: {food_name}")
        
        food_type = self.classify_food_type(food_name)
        validation_result = {
            'food_name': food_name,
            'food_type': food_type,
            'is_valid': True,
            'warnings': [],
            'errors': [],
            'suggestions': []
        }
        
        try:
            # Extrai valores nutricionais
            kcal = float(nutrition_data.get('kcal', 0))
            prot = float(nutrition_data.get('prot', 0))
            carb = float(nutrition_data.get('carb', 0))
            fat = float(nutrition_data.get('fat', 0))
            
            # Valida calorias
            kcal_range = self.validation_rules['kcal_ranges'].get(food_type, self.validation_rules['kcal_ranges']['default'])
            if not (kcal_range[0] <= kcal <= kcal_range[1]):
                validation_result['warnings'].append(
                    f"Calorias ({kcal}) fora da faixa esperada para {food_type} ({kcal_range[0]}-{kcal_range[1]} kcal/100g)"
                )
            
            # Valida proteínas
            prot_range = self.validation_rules['protein_ranges'].get(food_type, self.validation_rules['protein_ranges']['default'])
            if not (prot_range[0] <= prot <= prot_range[1]):
                validation_result['warnings'].append(
                    f"Proteínas ({prot}g) fora da faixa esperada para {food_type} ({prot_range[0]}-{prot_range[1]}g/100g)"
                )
            
            # Valida carboidratos
            carb_range = self.validation_rules['carb_ranges'].get(food_type, self.validation_rules['carb_ranges']['default'])
            if not (carb_range[0] <= carb <= carb_range[1]):
                validation_result['warnings'].append(
                    f"Carboidratos ({carb}g) fora da faixa esperada para {food_type} ({carb_range[0]}-{carb_range[1]}g/100g)"
                )
            
            # Valida gorduras
            fat_range = self.validation_rules['fat_ranges'].get(food_type, self.validation_rules['fat_ranges']['default'])
            if not (fat_range[0] <= fat <= fat_range[1]):
                validation_result['warnings'].append(
                    f"Gorduras ({fat}g) fora da faixa esperada para {food_type} ({fat_range[0]}-{fat_range[1]}g/100g)"
                )
            
            # Validação de consistência energética
            calculated_kcal = (prot * 4) + (carb * 4) + (fat * 9)
            kcal_difference = abs(kcal - calculated_kcal)
            
            if kcal_difference > 20:  # Tolerância de 20 kcal
                validation_result['errors'].append(
                    f"Inconsistência energética: calorias declaradas ({kcal}) vs calculadas ({calculated_kcal:.1f})"
                )
                validation_result['is_valid'] = False
            
            # Sugestões de correção
            if validation_result['warnings']:
                validation_result['suggestions'].extend(self._generate_suggestions(food_type, nutrition_data))
            
            # Score de validação (0-10)
            validation_result['score'] = self._calculate_validation_score(validation_result)
            
            self.log_message(f"Validação concluída para {food_name}: Score {validation_result['score']}/10")
            
        except (ValueError, TypeError) as e:
            validation_result['errors'].append(f"Erro ao processar dados nutricionais: {str(e)}")
            validation_result['is_valid'] = False
            validation_result['score'] = 0
        
        return validation_result
    
    def _generate_suggestions(self, food_type: str, nutrition_data: Dict) -> List[str]:
        """Gera sugestões de correção baseadas no tipo de alimento"""
        suggestions = []
        
        kcal = float(nutrition_data.get('kcal', 0))
        prot = float(nutrition_data.get('prot', 0))
        carb = float(nutrition_data.get('carb', 0))
        fat = float(nutrition_data.get('fat', 0))
        
        # Sugestões específicas por tipo
        if food_type == 'carnes':
            if prot < 15:
                suggestions.append("Proteínas muito baixas para carne. Verifique se não é um corte muito gorduroso.")
            if carb > 2:
                suggestions.append("Carboidratos altos para carne. Verifique se não há ingredientes adicionais.")
        
        elif food_type == 'frutas':
            if prot > 3:
                suggestions.append("Proteínas altas para fruta. Verifique se não é uma fruta desidratada ou processada.")
            if fat > 1:
                suggestions.append("Gorduras altas para fruta. Verifique se não é abacate ou coco.")
        
        elif food_type == 'cereais':
            if prot > 15:
                suggestions.append("Proteínas altas para cereal. Verifique se não é um cereal enriquecido.")
            if carb < 60:
                suggestions.append("Carboidratos baixos para cereal. Verifique se não é um cereal integral.")
        
        return suggestions
    
    def _calculate_validation_score(self, validation_result: Dict) -> float:
        """Calcula um score de validação de 0 a 10"""
        score = 10.0
        
        # Penaliza por warnings (1 ponto por warning)
        score -= len(validation_result['warnings']) * 1.0
        
        # Penaliza por errors (3 pontos por error)
        score -= len(validation_result['errors']) * 3.0
        
        # Garante que o score não seja negativo
        return max(0.0, score)
    
    def validate_multiple_foods(self, foods_data: List[Dict]) -> Dict:
        """
        Valida múltiplos alimentos de uma vez
        """
        self.log_message(f"Iniciando validação de {len(foods_data)} alimentos")
        
        results = {
            'total_foods': len(foods_data),
            'valid_foods': 0,
            'invalid_foods': 0,
            'average_score': 0.0,
            'validations': []
        }
        
        total_score = 0.0
        
        for food_data in foods_data:
            food_name = food_data.get('nome', 'Alimento desconhecido')
            validation = self.validate_macro_ranges(food_name, food_data)
            
            results['validations'].append(validation)
            total_score += validation['score']
            
            if validation['is_valid']:
                results['valid_foods'] += 1
            else:
                results['invalid_foods'] += 1
        
        results['average_score'] = total_score / len(foods_data) if foods_data else 0.0
        
        self.log_message(f"Validação concluída: {results['valid_foods']} válidos, {results['invalid_foods']} inválidos")
        
        return results
    
    def get_validation_report(self, validation_result: Dict) -> str:
        """
        Gera um relatório textual da validação
        """
        report = f"RELATÓRIO DE VALIDAÇÃO - {validation_result['food_name']}\n"
        report += "=" * 50 + "\n"
        report += f"Tipo de alimento: {validation_result['food_type']}\n"
        report += f"Status: {'✓ VÁLIDO' if validation_result['is_valid'] else '✗ INVÁLIDO'}\n"
        report += f"Score: {validation_result['score']:.1f}/10\n\n"
        
        if validation_result['warnings']:
            report += "AVISOS:\n"
            for warning in validation_result['warnings']:
                report += f"⚠️  {warning}\n"
            report += "\n"
        
        if validation_result['errors']:
            report += "ERROS:\n"
            for error in validation_result['errors']:
                report += f"❌ {error}\n"
            report += "\n"
        
        if validation_result['suggestions']:
            report += "SUGESTÕES:\n"
            for suggestion in validation_result['suggestions']:
                report += f"💡 {suggestion}\n"
        
        return report
