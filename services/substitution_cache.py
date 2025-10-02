"""
Sistema de Substituição de Alimentos - Nova Arquitetura
SubstitutionCache - Sistema de cache inteligente
"""

import time
import threading
from typing import Dict, Any, Optional, List, Tuple
from datetime import datetime, timedelta
from collections import OrderedDict

from .substitution_config import SubstitutionConfig


class CacheItem:
    """Item do cache com metadados"""
    
    def __init__(self, value: Any, ttl: int = 3600):
        """
        Inicializa um item do cache.
        
        Args:
            value: Valor a ser armazenado
            ttl: Time to live em segundos
        """
        self.value = value
        self.created_at = datetime.now()
        self.expires_at = self.created_at + timedelta(seconds=ttl)
        self.access_count = 0
        self.last_accessed = self.created_at
    
    def is_expired(self) -> bool:
        """
        Verifica se o item expirou.
        
        Returns:
            True se o item expirou
        """
        return datetime.now() > self.expires_at
    
    def access(self) -> Any:
        """
        Acessa o item e atualiza metadados.
        
        Returns:
            Valor do item
        """
        self.access_count += 1
        self.last_accessed = datetime.now()
        return self.value
    
    def get_age(self) -> float:
        """
        Retorna a idade do item em segundos.
        
        Returns:
            Idade do item em segundos
        """
        return (datetime.now() - self.created_at).total_seconds()
    
    def get_time_to_expire(self) -> float:
        """
        Retorna o tempo até expirar em segundos.
        
        Returns:
            Tempo até expirar em segundos
        """
        return (self.expires_at - datetime.now()).total_seconds()


class SubstitutionCache:
    """
    Sistema de cache inteligente para o sistema de substituição.
    Gerencia cache com TTL, limpeza automática e estatísticas.
    """
    
    def __init__(self, config: SubstitutionConfig):
        """
        Inicializa o sistema de cache.
        
        Args:
            config: Configurações do sistema
        """
        self.config = config
        self.cache: OrderedDict[str, CacheItem] = OrderedDict()
        self.lock = threading.RLock()
        self.stats = {
            "hits": 0,
            "misses": 0,
            "sets": 0,
            "deletes": 0,
            "expired": 0,
            "clears": 0
        }
        
        # Inicia thread de limpeza se habilitado
        if config.is_cache_enabled():
            self._start_cleanup_thread()
    
    def _start_cleanup_thread(self) -> None:
        """Inicia thread de limpeza automática"""
        def cleanup_worker():
            while True:
                try:
                    time.sleep(self.config.cache.cleanup_interval)
                    self._cleanup_expired()
                except Exception:
                    # Thread de limpeza não deve falhar
                    pass
        
        cleanup_thread = threading.Thread(target=cleanup_worker, daemon=True)
        cleanup_thread.start()
    
    def get(self, key: str) -> Optional[Any]:
        """
        Obtém um valor do cache.
        
        Args:
            key: Chave do cache
            
        Returns:
            Valor do cache ou None se não encontrado/expirado
        """
        if not self.config.is_cache_enabled():
            return None
        
        with self.lock:
            if key in self.cache:
                item = self.cache[key]
                
                if item.is_expired():
                    # Remove item expirado
                    del self.cache[key]
                    self.stats["expired"] += 1
                    self.stats["misses"] += 1
                    return None
                
                # Move para o final (LRU)
                self.cache.move_to_end(key)
                
                # Acessa o item
                value = item.access()
                self.stats["hits"] += 1
                return value
            
            self.stats["misses"] += 1
            return None
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """
        Define um valor no cache.
        
        Args:
            key: Chave do cache
            value: Valor a ser armazenado
            ttl: Time to live em segundos (usa padrão se None)
            
        Returns:
            True se o valor foi armazenado com sucesso
        """
        if not self.config.is_cache_enabled():
            return False
        
        try:
            with self.lock:
                # Remove item existente se houver
                if key in self.cache:
                    del self.cache[key]
                
                # Verifica limite de tamanho
                if len(self.cache) >= self.config.get_cache_max_size():
                    self._evict_oldest()
                
                # Cria novo item
                cache_ttl = ttl or self.config.get_cache_ttl()
                item = CacheItem(value, cache_ttl)
                
                # Adiciona ao cache
                self.cache[key] = item
                self.stats["sets"] += 1
                
                return True
                
        except Exception:
            return False
    
    def delete(self, key: str) -> bool:
        """
        Remove um valor do cache.
        
        Args:
            key: Chave do cache
            
        Returns:
            True se o valor foi removido com sucesso
        """
        with self.lock:
            if key in self.cache:
                del self.cache[key]
                self.stats["deletes"] += 1
                return True
            return False
    
    def clear(self) -> bool:
        """
        Limpa todo o cache.
        
        Returns:
            True se o cache foi limpo com sucesso
        """
        try:
            with self.lock:
                self.cache.clear()
                self.stats["clears"] += 1
                return True
        except Exception:
            return False
    
    def exists(self, key: str) -> bool:
        """
        Verifica se uma chave existe no cache.
        
        Args:
            key: Chave do cache
            
        Returns:
            True se a chave existe e não expirou
        """
        if not self.config.is_cache_enabled():
            return False
        
        with self.lock:
            if key in self.cache:
                item = self.cache[key]
                if item.is_expired():
                    del self.cache[key]
                    self.stats["expired"] += 1
                    return False
                return True
            return False
    
    def get_ttl(self, key: str) -> Optional[float]:
        """
        Retorna o TTL restante de uma chave.
        
        Args:
            key: Chave do cache
            
        Returns:
            TTL restante em segundos ou None se não encontrado
        """
        with self.lock:
            if key in self.cache:
                item = self.cache[key]
                if item.is_expired():
                    del self.cache[key]
                    return None
                return item.get_time_to_expire()
            return None
    
    def _evict_oldest(self) -> None:
        """Remove o item mais antigo do cache (LRU)"""
        if self.cache:
            oldest_key = next(iter(self.cache))
            del self.cache[oldest_key]
    
    def _cleanup_expired(self) -> None:
        """Remove itens expirados do cache"""
        with self.lock:
            expired_keys = []
            for key, item in self.cache.items():
                if item.is_expired():
                    expired_keys.append(key)
            
            for key in expired_keys:
                del self.cache[key]
                self.stats["expired"] += 1
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Retorna estatísticas do cache.
        
        Returns:
            Dicionário com estatísticas
        """
        with self.lock:
            total_requests = self.stats["hits"] + self.stats["misses"]
            hit_rate = (self.stats["hits"] / total_requests * 100) if total_requests > 0 else 0
            
            return {
                "enabled": self.config.is_cache_enabled(),
                "size": len(self.cache),
                "max_size": self.config.get_cache_max_size(),
                "ttl": self.config.get_cache_ttl(),
                "hits": self.stats["hits"],
                "misses": self.stats["misses"],
                "hit_rate": round(hit_rate, 2),
                "sets": self.stats["sets"],
                "deletes": self.stats["deletes"],
                "expired": self.stats["expired"],
                "clears": self.stats["clears"],
                "memory_usage": self._estimate_memory_usage()
            }
    
    def _estimate_memory_usage(self) -> int:
        """
        Estima o uso de memória do cache.
        
        Returns:
            Uso de memória estimado em bytes
        """
        try:
            import sys
            total_size = 0
            for key, item in self.cache.items():
                total_size += sys.getsizeof(key)
                total_size += sys.getsizeof(item.value)
                total_size += sys.getsizeof(item)
            return total_size
        except Exception:
            return 0
    
    def get_keys(self) -> List[str]:
        """
        Retorna lista de chaves do cache.
        
        Returns:
            Lista de chaves
        """
        with self.lock:
            return list(self.cache.keys())
    
    def get_items_info(self) -> List[Dict[str, Any]]:
        """
        Retorna informações sobre todos os itens do cache.
        
        Returns:
            Lista com informações dos itens
        """
        with self.lock:
            items_info = []
            for key, item in self.cache.items():
                items_info.append({
                    "key": key,
                    "age": item.get_age(),
                    "time_to_expire": item.get_time_to_expire(),
                    "access_count": item.access_count,
                    "last_accessed": item.last_accessed.isoformat(),
                    "expired": item.is_expired()
                })
            return items_info
    
    def warm_up(self, warm_up_data: Dict[str, Any]) -> int:
        """
        Pré-carrega o cache com dados.
        
        Args:
            warm_up_data: Dicionário com dados para pré-carregar
            
        Returns:
            Número de itens pré-carregados
        """
        if not self.config.is_cache_enabled():
            return 0
        
        loaded_count = 0
        for key, value in warm_up_data.items():
            if self.set(key, value):
                loaded_count += 1
        
        return loaded_count
    
    def get_cache_key_for_substitution(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float
    ) -> str:
        """
        Gera chave de cache para substituição.
        
        Args:
            original_food: Alimento original
            substitute_food: Alimento substituto
            quantity: Quantidade
            
        Returns:
            Chave de cache
        """
        return f"substitution:{original_food}:{substitute_food}:{quantity}"
    
    def get_cache_key_for_similarity(
        self, 
        food_name: str, 
        limit: int, 
        tolerance: float
    ) -> str:
        """
        Gera chave de cache para busca de similares.
        
        Args:
            food_name: Nome do alimento
            limit: Limite de resultados
            tolerance: Tolerância
            
        Returns:
            Chave de cache
        """
        return f"similarity:{food_name}:{limit}:{tolerance}"
    
    def get_cache_key_for_validation(
        self, 
        original_food: str, 
        substitute_food: str, 
        quantity: float
    ) -> str:
        """
        Gera chave de cache para validação.
        
        Args:
            original_food: Alimento original
            substitute_food: Alimento substituto
            quantity: Quantidade
            
        Returns:
            Chave de cache
        """
        return f"validation:{original_food}:{substitute_food}:{quantity}"
    
    def invalidate_pattern(self, pattern: str) -> int:
        """
        Invalida chaves que correspondem a um padrão.
        
        Args:
            pattern: Padrão para invalidação
            
        Returns:
            Número de chaves invalidadas
        """
        with self.lock:
            keys_to_remove = []
            for key in self.cache.keys():
                if pattern in key:
                    keys_to_remove.append(key)
            
            for key in keys_to_remove:
                del self.cache[key]
                self.stats["deletes"] += 1
            
            return len(keys_to_remove)
    
    def is_healthy(self) -> bool:
        """
        Verifica se o cache está saudável.
        
        Returns:
            True se o cache está saudável
        """
        try:
            with self.lock:
                # Verifica se há muitos itens expirados
                expired_count = sum(1 for item in self.cache.values() if item.is_expired())
                total_count = len(self.cache)
                
                if total_count > 0:
                    expired_ratio = expired_count / total_count
                    if expired_ratio > 0.5:  # Mais de 50% expirados
                        return False
                
                # Verifica se o cache não está muito cheio
                if total_count >= self.config.get_cache_max_size() * 0.9:
                    return False
                
                return True
        except Exception:
            return False
