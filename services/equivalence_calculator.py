"""
Sistema de Substituição de Alimentos - Nova Arquitetura
EquivalenceCalculator - Cálculo preciso de equivalências
"""

import json
import os
from typing import Dict, Any, List, Optional, Tuple
from datetime import datetime
import math

from .substitution_config import SubstitutionConfig
from .substitution_logger import SubstitutionLogger


class EquivalenceCalculator:
    """
    Calculador de equivalências para o sistema de substituição.
    Calcula ratios, quantidades equivalentes e diferenças nutricionais.
    """
    
    def __init__(self, config: SubstitutionConfig, logger: SubstitutionLogger):
        """
        Inicializa o calculador de equivalências.
        
        Args:
            config: Configurações do sistema
            logger: Sistema de logging
        """
        self.config = config
        self.logger = logger
        self.food_library = self._load_food_library()
        self.substitutions_db = self._load_substitutions_db()
        
        self.logger.info("EquivalenceCalculator inicializado")
    
    def _load_food_library(self) -> Dict[str, Any]:
        """
        Carrega a biblioteca de alimentos.
        
        Returns:
            Dicionário com a biblioteca de alimentos
        """
        try:
            food_library_path = "food_library.json"
            if os.path.exists(food_library_path):
                with open(food_library_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                self.logger.warning("Arquivo food_library.json não encontrado")
                return {}
        except Exception as e:
            self.logger.error(f"Erro ao carregar biblioteca de alimentos: {e}")
            return {}
    
    def _load_substitutions_db(self) -> Dict[str, Any]:
        """
        Carrega a base de dados de substituições.
        
        Returns:
            Dicionário com as substituições configuradas
        """
        try:
            substitutions_path = "food_substitutions.json"
            if os.path.exists(substitutions_path):
                with open(substitutions_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                self.logger.warning("Arquivo food_substitutions.json não encontrado")
                return {}
        except Exception as e:
            self.logger.error(f"Erro ao carregar base de substituições: {e}")
            return {}
    
    def calculate_equivalence(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float,
        unit: str = "g"
    ) -> Dict[str, Any]:
        """
        Calcula a equivalência entre dois alimentos.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            quantity: Quantidade do alimento original
            unit: Unidade de medida
            
        Returns:
            Dicionário com resultado do cálculo
        """
        start_time = datetime.now()
        
        try:
            self.logger.log_calculation("equivalence", original_food, substitute_food, 0, True, "Iniciando cálculo")
            
            # Normaliza nomes
            original_normalized = self._normalize_food_name(original_food)
            substitute_normalized = self._normalize_food_name(substitute_food)
            
            # Obtém dados dos alimentos
            original_data = self.food_library.get(original_normalized, {})
            substitute_data = self.food_library.get(substitute_normalized, {})
            
            if not original_data or not substitute_data:
                return {
                    "success": False,
                    "message": "Dados dos alimentos não encontrados na biblioteca"
                }
            
            # Calcula ratio
            ratio_result = self._calculate_ratio(original_normalized, substitute_normalized)
            
            if not ratio_result["success"]:
                return ratio_result
            
            ratio = ratio_result["ratio"]
            
            # Calcula quantidade equivalente
            substitute_quantity = self._calculate_substitute_quantity(quantity, ratio)
            
            # Calcula diferenças nutricionais
            macros_difference = self._calculate_macros_difference(
                original_data, substitute_data, quantity, substitute_quantity
            )
            
            # Calcula score de compatibilidade
            compatibility_score = self._calculate_compatibility_score(
                original_data, substitute_data, ratio
            )
            
            # Validação de macros se habilitada
            if self.config.is_macro_validation_enabled():
                validation_result = self._validate_macro_differences(macros_difference)
                if not validation_result["valid"]:
                    self.logger.log_calculation("equivalence", original_food, substitute_food, ratio, False, validation_result["message"])
                    return {
                        "success": False,
                        "message": validation_result["message"],
                        "ratio": ratio,
                        "compatibility_score": compatibility_score
                    }
            
            # Resultado final
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_performance("calculation", duration, True)
            
            result = {
                "success": True,
                "message": "Equivalência calculada com sucesso",
                "ratio": round(ratio, self.config.get_calculation_precision()),
                "substitute_quantity": round(substitute_quantity, self.config.get_calculation_precision()),
                "compatibility_score": round(compatibility_score, 3),
                "macros_difference": macros_difference,
                "calculation_time": duration
            }
            
            self.logger.log_calculation("equivalence", original_food, substitute_food, ratio, True, "Cálculo concluído com sucesso")
            return result
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_performance("calculation", duration, False, str(e))
            self.logger.error(f"Erro no cálculo de equivalência: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno no cálculo: {str(e)}",
                "ratio": 0,
                "compatibility_score": 0,
                "calculation_time": duration
            }
    
    def _calculate_ratio(
        self, 
        original_food: str, 
        substitute_food: str
    ) -> Dict[str, Any]:
        """
        Calcula o ratio entre dois alimentos.
        
        Args:
            original_food: Nome do alimento original normalizado
            substitute_food: Nome do alimento substituto normalizado
            
        Returns:
            Resultado do cálculo do ratio
        """
        # Verifica se há substituição configurada
        substitution_key = f"{original_food}:{substitute_food}"
        reverse_key = f"{substitute_food}:{original_food}"
        
        if substitution_key in self.substitutions_db:
            substitution_data = self.substitutions_db[substitution_key]
            ratio = substitution_data.get("ratio", self.config.get_default_ratio())
            
            # Valida ratio
            min_ratio, max_ratio = self.config.get_ratio_range()
            if min_ratio <= ratio <= max_ratio:
                return {"success": True, "ratio": ratio, "source": "configured"}
            else:
                return {
                    "success": False,
                    "message": f"Ratio configurado inválido: {ratio} (deve estar entre {min_ratio} e {max_ratio})"
                }
        
        elif reverse_key in self.substitutions_db:
            substitution_data = self.substitutions_db[reverse_key]
            ratio = 1.0 / substitution_data.get("ratio", self.config.get_default_ratio())
            
            # Valida ratio
            min_ratio, max_ratio = self.config.get_ratio_range()
            if min_ratio <= ratio <= max_ratio:
                return {"success": True, "ratio": ratio, "source": "configured_reverse"}
            else:
                return {
                    "success": False,
                    "message": f"Ratio reverso inválido: {ratio} (deve estar entre {min_ratio} e {max_ratio})"
                }
        
        # Calcula ratio baseado em similaridade nutricional
        ratio_result = self._calculate_nutritional_ratio(original_food, substitute_food)
        
        if ratio_result["success"]:
            return ratio_result
        else:
            # Usa ratio padrão como fallback
            return {
                "success": True,
                "ratio": self.config.get_default_ratio(),
                "source": "default"
            }
    
    def _calculate_nutritional_ratio(
        self, 
        original_food: str, 
        substitute_food: str
    ) -> Dict[str, Any]:
        """
        Calcula ratio baseado em similaridade nutricional.
        
        Args:
            original_food: Nome do alimento original normalizado
            substitute_food: Nome do alimento substituto normalizado
            
        Returns:
            Resultado do cálculo do ratio nutricional
        """
        try:
            original_data = self.food_library.get(original_food, {})
            substitute_data = self.food_library.get(substitute_food, {})
            
            if not original_data or not substitute_data:
                return {"success": False, "message": "Dados dos alimentos não encontrados"}
            
            # Calcula ratio baseado em calorias
            original_calories = original_data.get("calories", 0)
            substitute_calories = substitute_data.get("calories", 0)
            
            if original_calories > 0 and substitute_calories > 0:
                ratio = original_calories / substitute_calories
                
                # Valida ratio
                min_ratio, max_ratio = self.config.get_ratio_range()
                if min_ratio <= ratio <= max_ratio:
                    return {"success": True, "ratio": ratio, "source": "nutritional_calories"}
            
            # Calcula ratio baseado em proteína
            original_protein = original_data.get("protein", 0)
            substitute_protein = substitute_data.get("protein", 0)
            
            if original_protein > 0 and substitute_protein > 0:
                ratio = original_protein / substitute_protein
                
                # Valida ratio
                min_ratio, max_ratio = self.config.get_ratio_range()
                if min_ratio <= ratio <= max_ratio:
                    return {"success": True, "ratio": ratio, "source": "nutritional_protein"}
            
            return {"success": False, "message": "Não foi possível calcular ratio nutricional"}
            
        except Exception as e:
            return {"success": False, "message": f"Erro no cálculo do ratio nutricional: {str(e)}"}
    
    def _calculate_substitute_quantity(self, original_quantity: float, ratio: float) -> float:
        """
        Calcula a quantidade do alimento substituto.
        
        Args:
            original_quantity: Quantidade do alimento original
            ratio: Ratio de equivalência
            
        Returns:
            Quantidade do alimento substituto
        """
        return original_quantity * ratio
    
    def _calculate_macros_difference(
        self, 
        original_data: Dict[str, Any], 
        substitute_data: Dict[str, Any],
        original_quantity: float,
        substitute_quantity: float
    ) -> Dict[str, float]:
        """
        Calcula diferenças nutricionais entre os alimentos.
        
        Args:
            original_data: Dados do alimento original
            substitute_data: Dados do alimento substituto
            original_quantity: Quantidade do alimento original
            substitute_quantity: Quantidade do alimento substituto
            
        Returns:
            Dicionário com diferenças nutricionais
        """
        macros = ["protein", "carbs", "fat", "fiber", "sugar", "calories"]
        differences = {}
        
        for macro in macros:
            original_value = original_data.get(macro, 0)
            substitute_value = substitute_data.get(macro, 0)
            
            # Calcula valores por 100g
            original_per_100g = original_value
            substitute_per_100g = substitute_value
            
            # Calcula valores para as quantidades específicas
            original_total = (original_per_100g * original_quantity) / 100
            substitute_total = (substitute_per_100g * substitute_quantity) / 100
            
            # Calcula diferença
            difference = substitute_total - original_total
            differences[macro] = round(difference, self.config.get_calculation_precision())
        
        return differences
    
    def _calculate_compatibility_score(
        self, 
        original_data: Dict[str, Any], 
        substitute_data: Dict[str, Any],
        ratio: float
    ) -> float:
        """
        Calcula score de compatibilidade entre alimentos.
        
        Args:
            original_data: Dados do alimento original
            substitute_data: Dados do alimento substituto
            ratio: Ratio de equivalência
            
        Returns:
            Score de compatibilidade (0-1)
        """
        try:
            # Score baseado em similaridade de macros
            macro_scores = []
            macros = ["protein", "carbs", "fat", "calories"]
            
            for macro in macros:
                original_value = original_data.get(macro, 0)
                substitute_value = substitute_data.get(macro, 0)
                
                if original_value > 0 and substitute_value > 0:
                    # Calcula similaridade relativa
                    diff = abs(original_value - substitute_value)
                    avg_value = (original_value + substitute_value) / 2
                    similarity = 1 - (diff / avg_value)
                    macro_scores.append(max(0, similarity))
            
            if macro_scores:
                macro_compatibility = sum(macro_scores) / len(macro_scores)
            else:
                macro_compatibility = 0.5
            
            # Score baseado no ratio
            min_ratio, max_ratio = self.config.get_ratio_range()
            ratio_score = 1.0 if min_ratio <= ratio <= max_ratio else 0.5
            
            # Score final (média ponderada)
            final_score = (macro_compatibility * 0.7) + (ratio_score * 0.3)
            
            return max(0, min(1, final_score))
            
        except Exception:
            return 0.5  # Score neutro em caso de erro
    
    def _validate_macro_differences(self, macros_difference: Dict[str, float]) -> Dict[str, Any]:
        """
        Valida se as diferenças nutricionais estão dentro da tolerância.
        
        Args:
            macros_difference: Diferenças nutricionais
            
        Returns:
            Resultado da validação
        """
        tolerance = self.config.get_macro_tolerance()
        
        for macro, difference in macros_difference.items():
            if abs(difference) > tolerance * 100:  # Tolerância em gramas/calorias
                return {
                    "valid": False,
                    "message": f"Diferença de {macro} muito alta: {difference:.2f} (tolerância: {tolerance * 100:.2f})"
                }
        
        return {"valid": True, "message": "Diferenças nutricionais dentro da tolerância"}
    
    def _normalize_food_name(self, food_name: str) -> str:
        """
        Normaliza o nome do alimento.
        
        Args:
            food_name: Nome do alimento
            
        Returns:
            Nome normalizado
        """
        return food_name.lower().strip()
    
    def calculate_multiple_ratios(
        self, 
        original_food: str, 
        substitute_foods: List[str]
    ) -> Dict[str, Any]:
        """
        Calcula ratios para múltiplos alimentos substitutos.
        
        Args:
            original_food: Nome do alimento original
            substitute_foods: Lista de alimentos substitutos
            
        Returns:
            Dicionário com ratios calculados
        """
        start_time = datetime.now()
        
        try:
            self.logger.log_calculation("multiple_ratios", original_food, "multiple", 0, True, "Iniciando cálculo múltiplo")
            
            original_normalized = self._normalize_food_name(original_food)
            original_data = self.food_library.get(original_normalized, {})
            
            if not original_data:
                return {
                    "success": False,
                    "message": f"Alimento '{original_food}' não encontrado na biblioteca"
                }
            
            results = {}
            
            for substitute_food in substitute_foods:
                substitute_normalized = self._normalize_food_name(substitute_food)
                substitute_data = self.food_library.get(substitute_normalized, {})
                
                if substitute_data:
                    ratio_result = self._calculate_ratio(original_normalized, substitute_normalized)
                    
                    if ratio_result["success"]:
                        ratio = ratio_result["ratio"]
                        compatibility_score = self._calculate_compatibility_score(
                            original_data, substitute_data, ratio
                        )
                        
                        results[substitute_food] = {
                            "ratio": round(ratio, self.config.get_calculation_precision()),
                            "compatibility_score": round(compatibility_score, 3),
                            "source": ratio_result.get("source", "unknown")
                        }
                    else:
                        results[substitute_food] = {
                            "error": ratio_result["message"]
                        }
                else:
                    results[substitute_food] = {
                        "error": f"Alimento '{substitute_food}' não encontrado na biblioteca"
                    }
            
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_performance("multiple_calculation", duration, True)
            
            return {
                "success": True,
                "message": f"Ratios calculados para {len(results)} alimentos",
                "results": results,
                "calculation_time": duration
            }
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_performance("multiple_calculation", duration, False, str(e))
            self.logger.error(f"Erro no cálculo múltiplo de ratios: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno no cálculo múltiplo: {str(e)}",
                "calculation_time": duration
            }
    
    def get_food_nutritional_profile(self, food_name: str) -> Dict[str, Any]:
        """
        Retorna o perfil nutricional de um alimento.
        
        Args:
            food_name: Nome do alimento
            
        Returns:
            Perfil nutricional do alimento
        """
        normalized_name = self._normalize_food_name(food_name)
        food_data = self.food_library.get(normalized_name, {})
        
        if not food_data:
            return {
                "exists": False,
                "message": f"Alimento '{food_name}' não encontrado na biblioteca"
            }
        
        # Calcula perfil nutricional por 100g
        profile = {}
        macros = ["protein", "carbs", "fat", "fiber", "sugar", "calories"]
        
        for macro in macros:
            profile[macro] = food_data.get(macro, 0)
        
        # Calcula percentuais de macros
        total_calories = profile["calories"]
        if total_calories > 0:
            profile["protein_percentage"] = round((profile["protein"] * 4) / total_calories * 100, 1)
            profile["carbs_percentage"] = round((profile["carbs"] * 4) / total_calories * 100, 1)
            profile["fat_percentage"] = round((profile["fat"] * 9) / total_calories * 100, 1)
        else:
            profile["protein_percentage"] = 0
            profile["carbs_percentage"] = 0
            profile["fat_percentage"] = 0
        
        return {
            "exists": True,
            "food_name": food_name,
            "normalized_name": normalized_name,
            "profile": profile
        }
    
    def compare_foods(
        self, 
        food1: str, 
        food2: str, 
        quantity: float = 100
    ) -> Dict[str, Any]:
        """
        Compara dois alimentos nutricionalmente.
        
        Args:
            food1: Nome do primeiro alimento
            food2: Nome do segundo alimento
            quantity: Quantidade para comparação (em gramas)
            
        Returns:
            Comparação nutricional
        """
        try:
            food1_normalized = self._normalize_food_name(food1)
            food2_normalized = self._normalize_food_name(food2)
            
            food1_data = self.food_library.get(food1_normalized, {})
            food2_data = self.food_library.get(food2_normalized, {})
            
            if not food1_data or not food2_data:
                return {
                    "success": False,
                    "message": "Um ou ambos os alimentos não foram encontrados na biblioteca"
                }
            
            # Calcula valores para a quantidade especificada
            comparison = {}
            macros = ["protein", "carbs", "fat", "fiber", "sugar", "calories"]
            
            for macro in macros:
                food1_value = (food1_data.get(macro, 0) * quantity) / 100
                food2_value = (food2_data.get(macro, 0) * quantity) / 100
                difference = food2_value - food1_value
                
                comparison[macro] = {
                    "food1": round(food1_value, self.config.get_calculation_precision()),
                    "food2": round(food2_value, self.config.get_calculation_precision()),
                    "difference": round(difference, self.config.get_calculation_precision())
                }
            
            # Calcula ratio de equivalência
            ratio_result = self._calculate_ratio(food1_normalized, food2_normalized)
            ratio = ratio_result.get("ratio", 1.0) if ratio_result["success"] else 1.0
            
            # Calcula score de compatibilidade
            compatibility_score = self._calculate_compatibility_score(food1_data, food2_data, ratio)
            
            return {
                "success": True,
                "message": "Comparação realizada com sucesso",
                "food1": food1,
                "food2": food2,
                "quantity": quantity,
                "comparison": comparison,
                "ratio": round(ratio, self.config.get_calculation_precision()),
                "compatibility_score": round(compatibility_score, 3)
            }
            
        except Exception as e:
            self.logger.error(f"Erro na comparação de alimentos: {e}")
            return {
                "success": False,
                "message": f"Erro interno na comparação: {str(e)}"
            }
