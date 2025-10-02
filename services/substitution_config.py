"""
Sistema de Substituição de Alimentos - Nova Arquitetura
SubstitutionConfig - Gerenciamento centralizado de configurações
"""

import json
import os
from typing import Dict, Any, Optional, Tuple
from dataclasses import dataclass, asdict


@dataclass
class ToleranceConfig:
    """Configurações de tolerância para similaridade nutricional"""
    protein: float = 0.1
    carbs: float = 0.15
    fat: float = 0.2
    calories: float = 0.1
    fiber: float = 0.3
    sugar: float = 0.25


@dataclass
class CacheConfig:
    """Configurações do cache"""
    enabled: bool = True
    ttl: int = 3600  # Time to live em segundos
    max_size: int = 1000
    cleanup_interval: int = 300  # Intervalo de limpeza em segundos


@dataclass
class LoggingConfig:
    """Configurações de logging"""
    level: str = "INFO"
    file: str = "logs/substitution.log"
    max_size: int = 10485760  # 10MB
    backup_count: int = 5
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"


@dataclass
class SearchConfig:
    """Configurações de busca"""
    default_limit: int = 10
    max_limit: int = 50
    min_similarity_score: float = 0.7
    enable_fuzzy_search: bool = True
    fuzzy_threshold: float = 0.8


@dataclass
class CalculationConfig:
    """Configurações de cálculo"""
    precision: int = 2
    min_ratio: float = 0.1
    max_ratio: float = 10.0
    default_ratio: float = 1.0
    enable_macro_validation: bool = True
    macro_tolerance: float = 0.15


class SubstitutionConfig:
    """
    Gerenciador de configurações do sistema de substituição.
    Centraliza todas as configurações e permite atualização dinâmica.
    """
    
    def __init__(self, config_path: str = "substitution_config.json"):
        """
        Inicializa o gerenciador de configurações.
        
        Args:
            config_path: Caminho para o arquivo de configuração
        """
        self.config_path = config_path
        self.tolerance = ToleranceConfig()
        self.cache = CacheConfig()
        self.logging = LoggingConfig()
        self.search = SearchConfig()
        self.calculation = CalculationConfig()
        
        # Carrega configurações do arquivo se existir
        self.load_config()
    
    def load_config(self) -> bool:
        """
        Carrega configurações do arquivo.
        
        Returns:
            True se as configurações foram carregadas com sucesso
        """
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    config_data = json.load(f)
                
                # Atualiza configurações com dados do arquivo
                self._update_from_dict(config_data)
                return True
            else:
                # Cria arquivo com configurações padrão
                self.save_config()
                return True
                
        except Exception as e:
            print(f"Erro ao carregar configurações: {e}")
            return False
    
    def save_config(self) -> bool:
        """
        Salva configurações no arquivo.
        
        Returns:
            True se as configurações foram salvas com sucesso
        """
        try:
            # Cria diretório se não existir
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            
            config_data = self.get_all_config()
            
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config_data, f, indent=2, ensure_ascii=False)
            
            return True
            
        except Exception as e:
            print(f"Erro ao salvar configurações: {e}")
            return False
    
    def _update_from_dict(self, config_data: Dict[str, Any]) -> None:
        """
        Atualiza configurações a partir de um dicionário.
        
        Args:
            config_data: Dicionário com as configurações
        """
        # Atualiza tolerância
        if "tolerance" in config_data:
            tolerance_data = config_data["tolerance"]
            self.tolerance = ToleranceConfig(
                protein=tolerance_data.get("protein", self.tolerance.protein),
                carbs=tolerance_data.get("carbs", self.tolerance.carbs),
                fat=tolerance_data.get("fat", self.tolerance.fat),
                calories=tolerance_data.get("calories", self.tolerance.calories),
                fiber=tolerance_data.get("fiber", self.tolerance.fiber),
                sugar=tolerance_data.get("sugar", self.tolerance.sugar)
            )
        
        # Atualiza cache
        if "cache" in config_data:
            cache_data = config_data["cache"]
            self.cache = CacheConfig(
                enabled=cache_data.get("enabled", self.cache.enabled),
                ttl=cache_data.get("ttl", self.cache.ttl),
                max_size=cache_data.get("max_size", self.cache.max_size),
                cleanup_interval=cache_data.get("cleanup_interval", self.cache.cleanup_interval)
            )
        
        # Atualiza logging
        if "logging" in config_data:
            logging_data = config_data["logging"]
            self.logging = LoggingConfig(
                level=logging_data.get("level", self.logging.level),
                file=logging_data.get("file", self.logging.file),
                max_size=logging_data.get("max_size", self.logging.max_size),
                backup_count=logging_data.get("backup_count", self.logging.backup_count),
                format=logging_data.get("format", self.logging.format)
            )
        
        # Atualiza busca
        if "search" in config_data:
            search_data = config_data["search"]
            self.search = SearchConfig(
                default_limit=search_data.get("default_limit", self.search.default_limit),
                max_limit=search_data.get("max_limit", self.search.max_limit),
                min_similarity_score=search_data.get("min_similarity_score", self.search.min_similarity_score),
                enable_fuzzy_search=search_data.get("enable_fuzzy_search", self.search.enable_fuzzy_search),
                fuzzy_threshold=search_data.get("fuzzy_threshold", self.search.fuzzy_threshold)
            )
        
        # Atualiza cálculo
        if "calculation" in config_data:
            calculation_data = config_data["calculation"]
            self.calculation = CalculationConfig(
                precision=calculation_data.get("precision", self.calculation.precision),
                min_ratio=calculation_data.get("min_ratio", self.calculation.min_ratio),
                max_ratio=calculation_data.get("max_ratio", self.calculation.max_ratio),
                default_ratio=calculation_data.get("default_ratio", self.calculation.default_ratio),
                enable_macro_validation=calculation_data.get("enable_macro_validation", self.calculation.enable_macro_validation),
                macro_tolerance=calculation_data.get("macro_tolerance", self.calculation.macro_tolerance)
            )
    
    def get_all_config(self) -> Dict[str, Any]:
        """
        Retorna todas as configurações como dicionário.
        
        Returns:
            Dicionário com todas as configurações
        """
        return {
            "tolerance": asdict(self.tolerance),
            "cache": asdict(self.cache),
            "logging": asdict(self.logging),
            "search": asdict(self.search),
            "calculation": asdict(self.calculation)
        }
    
    def update_config(self, new_config: Dict[str, Any]) -> bool:
        """
        Atualiza configurações com novos valores.
        
        Args:
            new_config: Dicionário com as novas configurações
            
        Returns:
            True se a atualização foi bem-sucedida
        """
        try:
            # Valida as configurações antes de aplicar
            if not self._validate_config(new_config):
                return False
            
            # Atualiza configurações
            self._update_from_dict(new_config)
            
            # Salva no arquivo
            return self.save_config()
            
        except Exception as e:
            print(f"Erro ao atualizar configurações: {e}")
            return False
    
    def _validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Valida as configurações antes de aplicar.
        
        Args:
            config: Dicionário com as configurações a validar
            
        Returns:
            True se as configurações são válidas
        """
        try:
            # Valida tolerância
            if "tolerance" in config:
                tolerance = config["tolerance"]
                for key, value in tolerance.items():
                    if not isinstance(value, (int, float)) or value < 0 or value > 1:
                        print(f"Tolerância inválida para {key}: {value}")
                        return False
            
            # Valida cache
            if "cache" in config:
                cache = config["cache"]
                if "ttl" in cache and (not isinstance(cache["ttl"], int) or cache["ttl"] < 0):
                    print(f"TTL do cache inválido: {cache['ttl']}")
                    return False
                if "max_size" in cache and (not isinstance(cache["max_size"], int) or cache["max_size"] < 0):
                    print(f"Tamanho máximo do cache inválido: {cache['max_size']}")
                    return False
            
            # Valida busca
            if "search" in config:
                search = config["search"]
                if "default_limit" in search and (not isinstance(search["default_limit"], int) or search["default_limit"] < 1):
                    print(f"Limite padrão de busca inválido: {search['default_limit']}")
                    return False
                if "min_similarity_score" in search and (not isinstance(search["min_similarity_score"], (int, float)) or search["min_similarity_score"] < 0 or search["min_similarity_score"] > 1):
                    print(f"Score mínimo de similaridade inválido: {search['min_similarity_score']}")
                    return False
            
            # Valida cálculo
            if "calculation" in config:
                calculation = config["calculation"]
                if "precision" in calculation and (not isinstance(calculation["precision"], int) or calculation["precision"] < 0):
                    print(f"Precisão de cálculo inválida: {calculation['precision']}")
                    return False
                if "min_ratio" in calculation and (not isinstance(calculation["min_ratio"], (int, float)) or calculation["min_ratio"] <= 0):
                    print(f"Ratio mínimo inválido: {calculation['min_ratio']}")
                    return False
                if "max_ratio" in calculation and (not isinstance(calculation["max_ratio"], (int, float)) or calculation["max_ratio"] <= 0):
                    print(f"Ratio máximo inválido: {calculation['max_ratio']}")
                    return False
            
            return True
            
        except Exception as e:
            print(f"Erro ao validar configurações: {e}")
            return False
    
    def get_tolerance(self, macro: str) -> float:
        """
        Retorna a tolerância para um macro específico.
        
        Args:
            macro: Nome do macro (protein, carbs, fat, etc.)
            
        Returns:
            Valor da tolerância
        """
        return getattr(self.tolerance, macro, 0.1)
    
    def is_cache_enabled(self) -> bool:
        """
        Verifica se o cache está habilitado.
        
        Returns:
            True se o cache está habilitado
        """
        return self.cache.enabled
    
    def get_cache_ttl(self) -> int:
        """
        Retorna o TTL do cache.
        
        Returns:
            TTL do cache em segundos
        """
        return self.cache.ttl
    
    def get_cache_max_size(self) -> int:
        """
        Retorna o tamanho máximo do cache.
        
        Returns:
            Tamanho máximo do cache
        """
        return self.cache.max_size
    
    def get_logging_level(self) -> str:
        """
        Retorna o nível de logging.
        
        Returns:
            Nível de logging
        """
        return self.logging.level
    
    def get_logging_file(self) -> str:
        """
        Retorna o arquivo de log.
        
        Returns:
            Caminho do arquivo de log
        """
        return self.logging.file
    
    def get_search_default_limit(self) -> int:
        """
        Retorna o limite padrão de busca.
        
        Returns:
            Limite padrão de busca
        """
        return self.search.default_limit
    
    def get_search_max_limit(self) -> int:
        """
        Retorna o limite máximo de busca.
        
        Returns:
            Limite máximo de busca
        """
        return self.search.max_limit
    
    def get_min_similarity_score(self) -> float:
        """
        Retorna o score mínimo de similaridade.
        
        Returns:
            Score mínimo de similaridade
        """
        return self.search.min_similarity_score
    
    def get_calculation_precision(self) -> int:
        """
        Retorna a precisão de cálculo.
        
        Returns:
            Precisão de cálculo
        """
        return self.calculation.precision
    
    def get_ratio_range(self) -> Tuple[float, float]:
        """
        Retorna o range de ratios válidos.
        
        Returns:
            Tupla com (min_ratio, max_ratio)
        """
        return (self.calculation.min_ratio, self.calculation.max_ratio)
    
    def get_default_ratio(self) -> float:
        """
        Retorna o ratio padrão.
        
        Returns:
            Ratio padrão
        """
        return self.calculation.default_ratio
    
    def is_macro_validation_enabled(self) -> bool:
        """
        Verifica se a validação de macros está habilitada.
        
        Returns:
            True se a validação está habilitada
        """
        return self.calculation.enable_macro_validation
    
    def get_macro_tolerance(self) -> float:
        """
        Retorna a tolerância para validação de macros.
        
        Returns:
            Tolerância para validação de macros
        """
        return self.calculation.macro_tolerance
