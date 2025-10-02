"""
Sistema de Substituição de Alimentos - Nova Arquitetura
SubstitutionManager - Classe principal que coordena todas as operações
"""

import json
import os
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from datetime import datetime

from .substitution_validator import SubstitutionValidator
from .equivalence_calculator import EquivalenceCalculator
from .similar_food_finder import SimilarFoodFinder
from .substitution_cache import SubstitutionCache
from .substitution_logger import SubstitutionLogger
from .substitution_config import SubstitutionConfig


@dataclass
class SubstitutionResult:
    """Resultado de uma substituição de alimento"""
    original_food: str
    substitute_food: str
    original_quantity: float
    substitute_quantity: float
    ratio: float
    compatibility_score: float
    macros_difference: Dict[str, float]
    success: bool
    message: str
    timestamp: datetime


@dataclass
class SimilarFoodResult:
    """Resultado de busca por alimentos similares"""
    food_name: str
    similar_foods: List[Dict[str, Any]]
    total_found: int
    search_time: float
    success: bool
    message: str


class SubstitutionManager:
    """
    Gerenciador principal do sistema de substituição de alimentos.
    Coordena todas as operações de substituição, validação e busca.
    """
    
    def __init__(self, config_path: str = "substitution_config.json"):
        """
        Inicializa o SubstitutionManager com todos os componentes.
        
        Args:
            config_path: Caminho para o arquivo de configuração
        """
        self.config = SubstitutionConfig(config_path)
        self.logger = SubstitutionLogger(self.config)
        self.cache = SubstitutionCache(self.config)
        self.validator = SubstitutionValidator(self.config, self.logger)
        self.calculator = EquivalenceCalculator(self.config, self.logger)
        self.finder = SimilarFoodFinder(self.config, self.logger, self.cache)
        
        self.logger.info("SubstitutionManager inicializado com sucesso")
    
    def calculate_substitution(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float,
        unit: str = "g"
    ) -> SubstitutionResult:
        """
        Calcula a equivalência entre dois alimentos.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            quantity: Quantidade do alimento original
            unit: Unidade de medida
            
        Returns:
            SubstitutionResult com os dados da substituição
        """
        start_time = datetime.now()
        
        try:
            self.logger.info(f"Iniciando cálculo de substituição: {original_food} -> {substitute_food}")
            
            # Validação
            validation_result = self.validator.validate_substitution(
                original_food, substitute_food, quantity, unit
            )
            
            if not validation_result["valid"]:
                return SubstitutionResult(
                    original_food=original_food,
                    substitute_food=substitute_food,
                    original_quantity=quantity,
                    substitute_quantity=0,
                    ratio=0,
                    compatibility_score=0,
                    macros_difference={},
                    success=False,
                    message=validation_result["message"],
                    timestamp=start_time
                )
            
            # Cálculo da equivalência
            calculation_result = self.calculator.calculate_equivalence(
                original_food, substitute_food, quantity, unit
            )
            
            if not calculation_result["success"]:
                return SubstitutionResult(
                    original_food=original_food,
                    substitute_food=substitute_food,
                    original_quantity=quantity,
                    substitute_quantity=0,
                    ratio=0,
                    compatibility_score=0,
                    macros_difference={},
                    success=False,
                    message=calculation_result["message"],
                    timestamp=start_time
                )
            
            # Resultado final
            result = SubstitutionResult(
                original_food=original_food,
                substitute_food=substitute_food,
                original_quantity=quantity,
                substitute_quantity=calculation_result["substitute_quantity"],
                ratio=calculation_result["ratio"],
                compatibility_score=calculation_result["compatibility_score"],
                macros_difference=calculation_result["macros_difference"],
                success=True,
                message="Substituição calculada com sucesso",
                timestamp=start_time
            )
            
            self.logger.info(f"Substituição calculada: {result.substitute_quantity}{unit} de {substitute_food}")
            return result
            
        except Exception as e:
            self.logger.error(f"Erro ao calcular substituição: {str(e)}")
            return SubstitutionResult(
                original_food=original_food,
                substitute_food=substitute_food,
                original_quantity=quantity,
                substitute_quantity=0,
                ratio=0,
                compatibility_score=0,
                macros_difference={},
                success=False,
                message=f"Erro interno: {str(e)}",
                timestamp=start_time
            )
    
    def find_similar_foods(
        self, 
        food_name: str, 
        limit: int = 10,
        tolerance: float = 0.2
    ) -> SimilarFoodResult:
        """
        Busca alimentos similares ao alimento especificado.
        
        Args:
            food_name: Nome do alimento para buscar similares
            limit: Número máximo de resultados
            tolerance: Tolerância para similaridade nutricional
            
        Returns:
            SimilarFoodResult com os alimentos similares encontrados
        """
        start_time = datetime.now()
        
        try:
            self.logger.info(f"Buscando alimentos similares para: {food_name}")
            
            # Busca de alimentos similares
            search_result = self.finder.find_similar_foods(food_name, limit, tolerance)
            
            if not search_result["success"]:
                return SimilarFoodResult(
                    food_name=food_name,
                    similar_foods=[],
                    total_found=0,
                    search_time=0,
                    success=False,
                    message=search_result["message"]
                )
            
            # Resultado final
            result = SimilarFoodResult(
                food_name=food_name,
                similar_foods=search_result["similar_foods"],
                total_found=len(search_result["similar_foods"]),
                search_time=(datetime.now() - start_time).total_seconds(),
                success=True,
                message=f"Encontrados {len(search_result['similar_foods'])} alimentos similares"
            )
            
            self.logger.info(f"Busca concluída: {result.total_found} alimentos similares encontrados")
            return result
            
        except Exception as e:
            self.logger.error(f"Erro ao buscar alimentos similares: {str(e)}")
            return SimilarFoodResult(
                food_name=food_name,
                similar_foods=[],
                total_found=0,
                search_time=0,
                success=False,
                message=f"Erro interno: {str(e)}"
            )
    
    def validate_substitution(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float,
        unit: str = "g"
    ) -> Dict[str, Any]:
        """
        Valida uma substituição sem calcular a equivalência.
        
        Args:
            original_food: Nome do alimento original
            substitute_food: Nome do alimento substituto
            quantity: Quantidade do alimento original
            unit: Unidade de medida
            
        Returns:
            Dicionário com o resultado da validação
        """
        try:
            self.logger.info(f"Validando substituição: {original_food} -> {substitute_food}")
            
            validation_result = self.validator.validate_substitution(
                original_food, substitute_food, quantity, unit
            )
            
            return {
                "valid": validation_result["valid"],
                "message": validation_result["message"],
                "suggestions": validation_result.get("suggestions", []),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Erro ao validar substituição: {str(e)}")
            return {
                "valid": False,
                "message": f"Erro interno: {str(e)}",
                "suggestions": [],
                "timestamp": datetime.now().isoformat()
            }
    
    def get_substitution_config(self) -> Dict[str, Any]:
        """
        Retorna as configurações atuais do sistema.
        
        Returns:
            Dicionário com as configurações
        """
        try:
            return self.config.get_all_config()
        except Exception as e:
            self.logger.error(f"Erro ao obter configurações: {str(e)}")
            return {}
    
    def update_substitution_config(self, new_config: Dict[str, Any]) -> bool:
        """
        Atualiza as configurações do sistema.
        
        Args:
            new_config: Novas configurações
            
        Returns:
            True se a atualização foi bem-sucedida
        """
        try:
            self.logger.info("Atualizando configurações do sistema")
            
            success = self.config.update_config(new_config)
            
            if success:
                # Reinicializar componentes com novas configurações
                self.cache = SubstitutionCache(self.config)
                self.finder = SimilarFoodFinder(self.config, self.logger, self.cache)
                
                self.logger.info("Configurações atualizadas com sucesso")
            else:
                self.logger.error("Falha ao atualizar configurações")
            
            return success
            
        except Exception as e:
            self.logger.error(f"Erro ao atualizar configurações: {str(e)}")
            return False
    
    def get_cache_stats(self) -> Dict[str, Any]:
        """
        Retorna estatísticas do cache.
        
        Returns:
            Dicionário com estatísticas do cache
        """
        try:
            return self.cache.get_stats()
        except Exception as e:
            self.logger.error(f"Erro ao obter estatísticas do cache: {str(e)}")
            return {}
    
    def clear_cache(self) -> bool:
        """
        Limpa o cache do sistema.
        
        Returns:
            True se o cache foi limpo com sucesso
        """
        try:
            self.logger.info("Limpando cache do sistema")
            success = self.cache.clear()
            
            if success:
                self.logger.info("Cache limpo com sucesso")
            else:
                self.logger.error("Falha ao limpar cache")
            
            return success
            
        except Exception as e:
            self.logger.error(f"Erro ao limpar cache: {str(e)}")
            return False
    
    def get_system_status(self) -> Dict[str, Any]:
        """
        Retorna o status geral do sistema.
        
        Returns:
            Dicionário com o status do sistema
        """
        try:
            return {
                "status": "operational",
                "components": {
                    "validator": "active",
                    "calculator": "active",
                    "finder": "active",
                    "cache": "active",
                    "logger": "active",
                    "config": "active"
                },
                "cache_stats": self.get_cache_stats(),
                "config": self.get_substitution_config(),
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            self.logger.error(f"Erro ao obter status do sistema: {str(e)}")
            return {
                "status": "error",
                "message": str(e),
                "timestamp": datetime.now().isoformat()
            }
