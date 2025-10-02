"""
Sistema de Substituição de Alimentos - Nova Arquitetura
SubstitutionLogger - Sistema de logging estruturado
"""

import logging
import os
from datetime import datetime
from typing import Dict, Any, Optional
from logging.handlers import RotatingFileHandler

from .substitution_config import SubstitutionConfig


class SubstitutionLogger:
    """
    Sistema de logging estruturado para o sistema de substituição.
    Gerencia logs de forma organizada e configurável.
    """
    
    def __init__(self, config: SubstitutionConfig):
        """
        Inicializa o sistema de logging.
        
        Args:
            config: Configurações do sistema
        """
        self.config = config
        self.logger = logging.getLogger("substitution_system")
        self.logger.setLevel(getattr(logging, config.get_logging_level()))
        
        # Remove handlers existentes para evitar duplicação
        for handler in self.logger.handlers[:]:
            self.logger.removeHandler(handler)
        
        # Configura formatação
        formatter = logging.Formatter(config.logging.format)
        
        # Handler para arquivo
        self._setup_file_handler(formatter)
        
        # Handler para console (apenas em desenvolvimento)
        self._setup_console_handler(formatter)
        
        # Log de inicialização
        self.info("Sistema de logging inicializado")
    
    def _setup_file_handler(self, formatter: logging.Formatter) -> None:
        """
        Configura o handler para arquivo.
        
        Args:
            formatter: Formatador de log
        """
        try:
            # Cria diretório de logs se não existir
            log_dir = os.path.dirname(self.config.get_logging_file())
            if log_dir:
                os.makedirs(log_dir, exist_ok=True)
            
            # Cria handler rotativo
            file_handler = RotatingFileHandler(
                self.config.get_logging_file(),
                maxBytes=self.config.logging.max_size,
                backupCount=self.config.logging.backup_count,
                encoding='utf-8'
            )
            file_handler.setFormatter(formatter)
            file_handler.setLevel(getattr(logging, self.config.get_logging_level()))
            
            self.logger.addHandler(file_handler)
            
        except Exception as e:
            print(f"Erro ao configurar handler de arquivo: {e}")
    
    def _setup_console_handler(self, formatter: logging.Formatter) -> None:
        """
        Configura o handler para console.
        
        Args:
            formatter: Formatador de log
        """
        try:
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            console_handler.setLevel(logging.INFO)  # Console sempre em INFO
            
            self.logger.addHandler(console_handler)
            
        except Exception as e:
            print(f"Erro ao configurar handler de console: {e}")
    
    def debug(self, message: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """
        Registra mensagem de debug.
        
        Args:
            message: Mensagem a ser registrada
            extra: Dados extras para o log
        """
        self._log(logging.DEBUG, message, extra)
    
    def info(self, message: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """
        Registra mensagem informativa.
        
        Args:
            message: Mensagem a ser registrada
            extra: Dados extras para o log
        """
        self._log(logging.INFO, message, extra)
    
    def warning(self, message: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """
        Registra mensagem de aviso.
        
        Args:
            message: Mensagem a ser registrada
            extra: Dados extras para o log
        """
        self._log(logging.WARNING, message, extra)
    
    def error(self, message: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """
        Registra mensagem de erro.
        
        Args:
            message: Mensagem a ser registrada
            extra: Dados extras para o log
        """
        self._log(logging.ERROR, message, extra)
    
    def critical(self, message: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """
        Registra mensagem crítica.
        
        Args:
            message: Mensagem a ser registrada
            extra: Dados extras para o log
        """
        self._log(logging.CRITICAL, message, extra)
    
    def _log(self, level: int, message: str, extra: Optional[Dict[str, Any]] = None) -> None:
        """
        Registra mensagem no nível especificado.
        
        Args:
            level: Nível do log
            message: Mensagem a ser registrada
            extra: Dados extras para o log
        """
        try:
            # Adiciona timestamp se não estiver nos extras
            if extra is None:
                extra = {}
            
            if "timestamp" not in extra:
                extra["timestamp"] = datetime.now().isoformat()
            
            # Adiciona informações do sistema
            extra["system"] = "substitution"
            
            self.logger.log(level, message, extra=extra)
            
        except Exception as e:
            # Fallback para print se o logging falhar
            print(f"Erro no sistema de logging: {e}")
            print(f"[{datetime.now()}] {message}")
    
    def log_substitution_attempt(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float,
        success: bool,
        message: str = ""
    ) -> None:
        """
        Registra uma tentativa de substituição.
        
        Args:
            original_food: Alimento original
            substitute_food: Alimento substituto
            quantity: Quantidade
            success: Se a substituição foi bem-sucedida
            message: Mensagem adicional
        """
        extra = {
            "operation": "substitution_attempt",
            "original_food": original_food,
            "substitute_food": substitute_food,
            "quantity": quantity,
            "success": success,
            "message": message
        }
        
        if success:
            self.info(f"Substituição bem-sucedida: {original_food} -> {substitute_food}", extra)
        else:
            self.warning(f"Substituição falhou: {original_food} -> {substitute_food} - {message}", extra)
    
    def log_similarity_search(
        self, 
        food_name: str, 
        results_count: int, 
        search_time: float,
        success: bool,
        message: str = ""
    ) -> None:
        """
        Registra uma busca por alimentos similares.
        
        Args:
            food_name: Nome do alimento
            results_count: Número de resultados
            search_time: Tempo de busca em segundos
            success: Se a busca foi bem-sucedida
            message: Mensagem adicional
        """
        extra = {
            "operation": "similarity_search",
            "food_name": food_name,
            "results_count": results_count,
            "search_time": search_time,
            "success": success,
            "message": message
        }
        
        if success:
            self.info(f"Busca por similares: {food_name} - {results_count} resultados em {search_time:.2f}s", extra)
        else:
            self.warning(f"Busca por similares falhou: {food_name} - {message}", extra)
    
    def log_validation(
        self, 
        operation: str, 
        food_name: str, 
        valid: bool,
        message: str = ""
    ) -> None:
        """
        Registra uma operação de validação.
        
        Args:
            operation: Tipo de operação
            food_name: Nome do alimento
            valid: Se a validação passou
            message: Mensagem adicional
        """
        extra = {
            "operation": f"validation_{operation}",
            "food_name": food_name,
            "valid": valid,
            "message": message
        }
        
        if valid:
            self.debug(f"Validação {operation} passou: {food_name}", extra)
        else:
            self.warning(f"Validação {operation} falhou: {food_name} - {message}", extra)
    
    def log_calculation(
        self, 
        operation: str, 
        original_food: str, 
        substitute_food: str,
        ratio: float,
        success: bool,
        message: str = ""
    ) -> None:
        """
        Registra uma operação de cálculo.
        
        Args:
            operation: Tipo de operação
            original_food: Alimento original
            substitute_food: Alimento substituto
            ratio: Ratio calculado
            success: Se o cálculo foi bem-sucedido
            message: Mensagem adicional
        """
        extra = {
            "operation": f"calculation_{operation}",
            "original_food": original_food,
            "substitute_food": substitute_food,
            "ratio": ratio,
            "success": success,
            "message": message
        }
        
        if success:
            self.info(f"Cálculo {operation} bem-sucedido: {original_food} -> {substitute_food} (ratio: {ratio})", extra)
        else:
            self.error(f"Cálculo {operation} falhou: {original_food} -> {substitute_food} - {message}", extra)
    
    def log_cache_operation(
        self, 
        operation: str, 
        key: str, 
        success: bool,
        message: str = ""
    ) -> None:
        """
        Registra uma operação de cache.
        
        Args:
            operation: Tipo de operação (get, set, delete, clear)
            key: Chave do cache
            success: Se a operação foi bem-sucedida
            message: Mensagem adicional
        """
        extra = {
            "operation": f"cache_{operation}",
            "cache_key": key,
            "success": success,
            "message": message
        }
        
        if success:
            self.debug(f"Cache {operation} bem-sucedido: {key}", extra)
        else:
            self.warning(f"Cache {operation} falhou: {key} - {message}", extra)
    
    def log_performance(
        self, 
        operation: str, 
        duration: float, 
        success: bool,
        message: str = ""
    ) -> None:
        """
        Registra métricas de performance.
        
        Args:
            operation: Tipo de operação
            duration: Duração em segundos
            success: Se a operação foi bem-sucedida
            message: Mensagem adicional
        """
        extra = {
            "operation": f"performance_{operation}",
            "duration": duration,
            "success": success,
            "message": message
        }
        
        if success:
            self.info(f"Performance {operation}: {duration:.3f}s", extra)
        else:
            self.warning(f"Performance {operation} falhou: {duration:.3f}s - {message}", extra)
    
    def log_system_event(
        self, 
        event: str, 
        details: Dict[str, Any],
        level: str = "INFO"
    ) -> None:
        """
        Registra um evento do sistema.
        
        Args:
            event: Tipo de evento
            details: Detalhes do evento
            level: Nível do log
        """
        extra = {
            "operation": "system_event",
            "event": event,
            "details": details
        }
        
        log_level = getattr(logging, level.upper(), logging.INFO)
        self._log(log_level, f"Evento do sistema: {event}", extra)
    
    def get_logger(self) -> logging.Logger:
        """
        Retorna o logger interno.
        
        Returns:
            Logger interno
        """
        return self.logger
    
    def set_level(self, level: str) -> None:
        """
        Define o nível de logging.
        
        Args:
            level: Nível de logging (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        try:
            log_level = getattr(logging, level.upper())
            self.logger.setLevel(log_level)
            
            # Atualiza handlers
            for handler in self.logger.handlers:
                if isinstance(handler, RotatingFileHandler):
                    handler.setLevel(log_level)
            
            self.info(f"Nível de logging alterado para: {level}")
            
        except AttributeError:
            self.error(f"Nível de logging inválido: {level}")
    
    def get_log_stats(self) -> Dict[str, Any]:
        """
        Retorna estatísticas do sistema de logging.
        
        Returns:
            Dicionário com estatísticas
        """
        try:
            stats = {
                "logger_name": self.logger.name,
                "level": self.logger.level,
                "handlers_count": len(self.logger.handlers),
                "handlers": []
            }
            
            for handler in self.logger.handlers:
                handler_info = {
                    "type": type(handler).__name__,
                    "level": handler.level
                }
                
                if isinstance(handler, RotatingFileHandler):
                    handler_info.update({
                        "filename": handler.baseFilename,
                        "max_bytes": handler.maxBytes,
                        "backup_count": handler.backupCount
                    })
                
                stats["handlers"].append(handler_info)
            
            return stats
            
        except Exception as e:
            self.error(f"Erro ao obter estatísticas do logging: {e}")
            return {}
