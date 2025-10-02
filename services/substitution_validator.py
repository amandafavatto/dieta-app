"""
Sistema de Substituição de Alimentos - Nova Arquitetura
SubstitutionValidator - Validação simples e consistente
"""

import json
import os
from typing import Dict, Any, List, Optional, Tuple
from datetime import datetime

from .substitution_config import SubstitutionConfig
from .substitution_logger import SubstitutionLogger


class SubstitutionValidator:
    """
    Validador para o sistema de substituição de alimentos.
    Valida entradas, existência de alimentos e parâmetros.
    """
    
    def __init__(self, config: SubstitutionConfig, logger: SubstitutionLogger):
        """
        Inicializa o validador.
        
        Args:
            config: Configurações do sistema
            logger: Sistema de logging
        """
        self.config = config
        self.logger = logger
        self.food_library = self._load_food_library()
        self.substitutions_db = self._load_substitutions_db()
        
        self.logger.info("SubstitutionValidator inicializado")
    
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
    
    def validate_substitution(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float,
        unit: str = "g"
    ) -> Dict[str, Any]:
        """
        Valida uma substituição completa.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            quantity: Quantidade do alimento original
            unit: Unidade de medida
            
        Returns:
            Dicionário com resultado da validação
        """
        start_time = datetime.now()
        
        try:
            self.logger.log_validation("substitution", original_food, True, "Iniciando validação")
            
            # Validação básica de parâmetros
            basic_validation = self._validate_basic_parameters(
                original_food, substitute_food, quantity, unit
            )
            
            if not basic_validation["valid"]:
                self.logger.log_validation("substitution", original_food, False, basic_validation["message"])
                return basic_validation
            
            # Validação de existência dos alimentos
            existence_validation = self._validate_food_existence(original_food, substitute_food)
            
            if not existence_validation["valid"]:
                self.logger.log_validation("substitution", original_food, False, existence_validation["message"])
                return existence_validation
            
            # Validação de compatibilidade
            compatibility_validation = self._validate_compatibility(original_food, substitute_food)
            
            if not compatibility_validation["valid"]:
                self.logger.log_validation("substitution", original_food, False, compatibility_validation["message"])
                return compatibility_validation
            
            # Validação de quantidade
            quantity_validation = self._validate_quantity(quantity, unit)
            
            if not quantity_validation["valid"]:
                self.logger.log_validation("substitution", original_food, False, quantity_validation["message"])
                return quantity_validation
            
            # Validação bem-sucedida
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_performance("validation", duration, True)
            
            result = {
                "valid": True,
                "message": "Substituição válida",
                "suggestions": compatibility_validation.get("suggestions", []),
                "validation_time": duration
            }
            
            self.logger.log_validation("substitution", original_food, True, "Validação concluída com sucesso")
            return result
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_performance("validation", duration, False, str(e))
            self.logger.error(f"Erro na validação de substituição: {e}")
            
            return {
                "valid": False,
                "message": f"Erro interno na validação: {str(e)}",
                "suggestions": [],
                "validation_time": duration
            }
    
    def _validate_basic_parameters(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float,
        unit: str
    ) -> Dict[str, Any]:
        """
        Valida parâmetros básicos.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            quantity: Quantidade
            unit: Unidade
            
        Returns:
            Resultado da validação
        """
        # Validação de nomes
        if not original_food or not isinstance(original_food, str):
            return {"valid": False, "message": "Nome do alimento original inválido"}
        
        if not substitute_food or not isinstance(substitute_food, str):
            return {"valid": False, "message": "Nome do alimento substituto inválido"}
        
        # Validação de quantidade
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            return {"valid": False, "message": "Quantidade deve ser um número positivo"}
        
        # Validação de unidade
        if not unit or not isinstance(unit, str):
            return {"valid": False, "message": "Unidade de medida inválida"}
        
        # Validação de nomes iguais
        if original_food.lower().strip() == substitute_food.lower().strip():
            return {"valid": False, "message": "Alimento original e substituto não podem ser iguais"}
        
        return {"valid": True, "message": "Parâmetros básicos válidos"}
    
    def _validate_food_existence(
        self, 
        original_food: str, 
        substitute_food: str
    ) -> Dict[str, Any]:
        """
        Valida se os alimentos existem na biblioteca.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            
        Returns:
            Resultado da validação
        """
        # Normaliza nomes
        original_normalized = self._normalize_food_name(original_food)
        substitute_normalized = self._normalize_food_name(substitute_food)
        
        # Verifica existência
        original_exists = self._food_exists(original_normalized)
        substitute_exists = self._food_exists(substitute_normalized)
        
        if not original_exists:
            suggestions = self._get_similar_food_names(original_food)
            return {
                "valid": False, 
                "message": f"Alimento '{original_food}' não encontrado na biblioteca",
                "suggestions": suggestions
            }
        
        if not substitute_exists:
            suggestions = self._get_similar_food_names(substitute_food)
            return {
                "valid": False, 
                "message": f"Alimento '{substitute_food}' não encontrado na biblioteca",
                "suggestions": suggestions
            }
        
        return {"valid": True, "message": "Alimentos encontrados na biblioteca"}
    
    def _validate_compatibility(
        self, 
        original_food: str, 
        substitute_food: str
    ) -> Dict[str, Any]:
        """
        Valida compatibilidade entre alimentos.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            
        Returns:
            Resultado da validação
        """
        # Normaliza nomes
        original_normalized = self._normalize_food_name(original_food)
        substitute_normalized = self._normalize_food_name(substitute_food)
        
        # Verifica se há substituição configurada
        substitution_key = f"{original_normalized}:{substitute_normalized}"
        reverse_key = f"{substitute_normalized}:{original_normalized}"
        
        if substitution_key in self.substitutions_db:
            return {"valid": True, "message": "Substituição configurada encontrada"}
        
        if reverse_key in self.substitutions_db:
            return {"valid": True, "message": "Substituição reversa configurada encontrada"}
        
        # Verifica compatibilidade nutricional básica
        compatibility_score = self._calculate_basic_compatibility(original_normalized, substitute_normalized)
        
        if compatibility_score < 0.3:
            suggestions = self._get_compatible_foods(original_normalized)
            return {
                "valid": False,
                "message": f"Alimentos podem não ser compatíveis (score: {compatibility_score:.2f})",
                "suggestions": suggestions
            }
        
        return {
            "valid": True, 
            "message": f"Alimentos compatíveis (score: {compatibility_score:.2f})",
            "compatibility_score": compatibility_score
        }
    
    def _validate_quantity(self, quantity: float, unit: str) -> Dict[str, Any]:
        """
        Valida quantidade e unidade.
        
        Args:
            quantity: Quantidade
            unit: Unidade
            
        Returns:
            Resultado da validação
        """
        # Validação de quantidade mínima
        if quantity < 1:
            return {"valid": False, "message": "Quantidade deve ser pelo menos 1"}
        
        # Validação de quantidade máxima
        if quantity > 10000:
            return {"valid": False, "message": "Quantidade muito alta (máximo: 10000)"}
        
        # Validação de unidade
        valid_units = ["g", "kg", "ml", "l", "unidade", "fatia", "colher", "xícara"]
        if unit.lower() not in valid_units:
            return {
                "valid": False, 
                "message": f"Unidade inválida. Unidades válidas: {', '.join(valid_units)}"
            }
        
        return {"valid": True, "message": "Quantidade e unidade válidas"}
    
    def _normalize_food_name(self, food_name: str) -> str:
        """
        Normaliza o nome do alimento.
        
        Args:
            food_name: Nome do alimento
            
        Returns:
            Nome normalizado
        """
        return food_name.lower().strip()
    
    def _food_exists(self, food_name: str) -> bool:
        """
        Verifica se um alimento existe na biblioteca.
        
        Args:
            food_name: Nome do alimento normalizado
            
        Returns:
            True se o alimento existe
        """
        if not self.food_library:
            return False
        
        # Busca exata
        if food_name in self.food_library:
            return True
        
        # Busca por similaridade
        for library_food in self.food_library.keys():
            if self._names_similar(food_name, library_food):
                return True
        
        return False
    
    def _names_similar(self, name1: str, name2: str, threshold: float = 0.8) -> bool:
        """
        Verifica se dois nomes são similares.
        
        Args:
            name1: Primeiro nome
            name2: Segundo nome
            threshold: Limiar de similaridade
            
        Returns:
            True se os nomes são similares
        """
        # Implementação simples de similaridade
        if name1 == name2:
            return True
        
        # Verifica se um nome contém o outro
        if name1 in name2 or name2 in name1:
            return True
        
        # Verifica similaridade de caracteres
        common_chars = set(name1) & set(name2)
        total_chars = set(name1) | set(name2)
        
        if total_chars:
            similarity = len(common_chars) / len(total_chars)
            return similarity >= threshold
        
        return False
    
    def _get_similar_food_names(self, food_name: str, limit: int = 5) -> List[str]:
        """
        Retorna nomes de alimentos similares.
        
        Args:
            food_name: Nome do alimento
            limit: Limite de resultados
            
        Returns:
            Lista de nomes similares
        """
        if not self.food_library:
            return []
        
        similar_foods = []
        food_name_lower = food_name.lower()
        
        for library_food in self.food_library.keys():
            if self._names_similar(food_name_lower, library_food.lower(), 0.6):
                similar_foods.append(library_food)
        
        return similar_foods[:limit]
    
    def _calculate_basic_compatibility(
        self, 
        original_food: str, 
        substitute_food: str
    ) -> float:
        """
        Calcula compatibilidade básica entre alimentos.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            
        Returns:
            Score de compatibilidade (0-1)
        """
        if not self.food_library:
            return 0.5  # Score neutro se não há biblioteca
        
        original_data = self.food_library.get(original_food, {})
        substitute_data = self.food_library.get(substitute_food, {})
        
        if not original_data or not substitute_data:
            return 0.5
        
        # Compara macros principais
        macros = ["protein", "carbs", "fat", "calories"]
        compatibility_scores = []
        
        for macro in macros:
            original_value = original_data.get(macro, 0)
            substitute_value = substitute_data.get(macro, 0)
            
            if original_value > 0 and substitute_value > 0:
                # Calcula similaridade relativa
                diff = abs(original_value - substitute_value)
                avg_value = (original_value + substitute_value) / 2
                similarity = 1 - (diff / avg_value)
                compatibility_scores.append(max(0, similarity))
        
        if compatibility_scores:
            return sum(compatibility_scores) / len(compatibility_scores)
        
        return 0.5
    
    def _get_compatible_foods(self, food_name: str, limit: int = 5) -> List[str]:
        """
        Retorna alimentos compatíveis.
        
        Args:
            food_name: Nome do alimento
            limit: Limite de resultados
            
        Returns:
            Lista de alimentos compatíveis
        """
        if not self.food_library:
            return []
        
        food_data = self.food_library.get(food_name, {})
        if not food_data:
            return []
        
        compatible_foods = []
        
        for library_food, library_data in self.food_library.items():
            if library_food == food_name:
                continue
            
            compatibility = self._calculate_basic_compatibility(food_name, library_food)
            if compatibility > 0.6:  # Limiar de compatibilidade
                compatible_foods.append((library_food, compatibility))
        
        # Ordena por compatibilidade
        compatible_foods.sort(key=lambda x: x[1], reverse=True)
        
        return [food[0] for food in compatible_foods[:limit]]
    
    def validate_food_name(self, food_name: str) -> Dict[str, Any]:
        """
        Valida apenas o nome do alimento.
        
        Args:
            food_name: Nome do alimento
            
        Returns:
            Resultado da validação
        """
        if not food_name or not isinstance(food_name, str):
            return {"valid": False, "message": "Nome do alimento inválido"}
        
        normalized_name = self._normalize_food_name(food_name)
        
        if self._food_exists(normalized_name):
            return {"valid": True, "message": "Alimento encontrado na biblioteca"}
        else:
            suggestions = self._get_similar_food_names(food_name)
            return {
                "valid": False,
                "message": f"Alimento '{food_name}' não encontrado",
                "suggestions": suggestions
            }
    
    def validate_quantity(self, quantity: float, unit: str) -> Dict[str, Any]:
        """
        Valida apenas quantidade e unidade.
        
        Args:
            quantity: Quantidade
            unit: Unidade
            
        Returns:
            Resultado da validação
        """
        return self._validate_quantity(quantity, unit)
    
    def get_food_info(self, food_name: str) -> Dict[str, Any]:
        """
        Retorna informações de um alimento.
        
        Args:
            food_name: Nome do alimento
            
        Returns:
            Informações do alimento
        """
        normalized_name = self._normalize_food_name(food_name)
        
        if self._food_exists(normalized_name):
            return {
                "exists": True,
                "data": self.food_library.get(normalized_name, {}),
                "normalized_name": normalized_name
            }
        else:
            return {
                "exists": False,
                "data": {},
                "normalized_name": normalized_name,
                "suggestions": self._get_similar_food_names(food_name)
            }
    
    def get_substitution_info(
        self, 
        original_food: str, 
        substitute_food: str
    ) -> Dict[str, Any]:
        """
        Retorna informações de uma substituição configurada.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            
        Returns:
            Informações da substituição
        """
        original_normalized = self._normalize_food_name(original_food)
        substitute_normalized = self._normalize_food_name(substitute_food)
        
        substitution_key = f"{original_normalized}:{substitute_normalized}"
        reverse_key = f"{substitute_normalized}:{original_normalized}"
        
        if substitution_key in self.substitutions_db:
            return {
                "exists": True,
                "data": self.substitutions_db[substitution_key],
                "key": substitution_key
            }
        elif reverse_key in self.substitutions_db:
            return {
                "exists": True,
                "data": self.substitutions_db[reverse_key],
                "key": reverse_key,
                "reversed": True
            }
        else:
            return {
                "exists": False,
                "data": {},
                "key": None
            }
