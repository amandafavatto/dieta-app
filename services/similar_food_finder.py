"""
Sistema de Substituição de Alimentos - Nova Arquitetura
SimilarFoodFinder - Busca rápida de alimentos similares
"""

import json
import os
from typing import Dict, Any, List, Optional, Tuple
from datetime import datetime
import math
from difflib import SequenceMatcher

from .substitution_config import SubstitutionConfig
from .substitution_logger import SubstitutionLogger
from .substitution_cache import SubstitutionCache


class SimilarFoodFinder:
    """
    Buscador de alimentos similares para o sistema de substituição.
    Implementa algoritmos otimizados para busca rápida e precisa.
    """
    
    def __init__(
        self, 
        config: SubstitutionConfig, 
        logger: SubstitutionLogger,
        cache: SubstitutionCache
    ):
        """
        Inicializa o buscador de alimentos similares.
        
        Args:
            config: Configurações do sistema
            logger: Sistema de logging
            cache: Sistema de cache
        """
        self.config = config
        self.logger = logger
        self.cache = cache
        self.food_library = self._load_food_library()
        self.food_index = self._build_food_index()
        
        self.logger.info("SimilarFoodFinder inicializado")
    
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
    
    def _build_food_index(self) -> Dict[str, List[str]]:
        """
        Constrói índice de alimentos para busca rápida.
        
        Returns:
            Índice de alimentos
        """
        index = {}
        
        for food_name in self.food_library.keys():
            # Índice por palavras-chave
            words = food_name.lower().split()
            for word in words:
                if len(word) >= 3:  # Ignora palavras muito curtas
                    if word not in index:
                        index[word] = []
                    index[word].append(food_name)
            
            # Índice por primeiras letras
            prefix = food_name[:3].lower()
            if prefix not in index:
                index[prefix] = []
            index[prefix].append(food_name)
        
        return index
    
    def find_similar_foods(
        self, 
        food_name: str, 
        limit: int = 10,
        tolerance: float = 0.2
    ) -> Dict[str, Any]:
        """
        Busca alimentos similares ao alimento especificado.
        
        Args:
            food_name: Nome do alimento para buscar similares
            limit: Número máximo de resultados
            tolerance: Tolerância para similaridade nutricional
            
        Returns:
            Dicionário com resultado da busca
        """
        start_time = datetime.now()
        
        try:
            self.logger.log_similarity_search(food_name, 0, 0, True, "Iniciando busca")
            
            # Verifica cache primeiro
            cache_key = self.cache.get_cache_key_for_similarity(food_name, limit, tolerance)
            cached_result = self.cache.get(cache_key)
            
            if cached_result:
                self.logger.log_cache_operation("get", cache_key, True)
                duration = (datetime.now() - start_time).total_seconds()
                self.logger.log_similarity_search(food_name, len(cached_result), duration, True, "Resultado do cache")
                return {
                    "success": True,
                    "message": f"Encontrados {len(cached_result)} alimentos similares (cache)",
                    "similar_foods": cached_result,
                    "search_time": duration
                }
            
            # Normaliza nome do alimento
            normalized_name = self._normalize_food_name(food_name)
            
            # Verifica se o alimento existe
            if normalized_name not in self.food_library:
                return {
                    "success": False,
                    "message": f"Alimento '{food_name}' não encontrado na biblioteca",
                    "similar_foods": [],
                    "search_time": 0
                }
            
            # Busca alimentos similares
            similar_foods = self._find_similar_foods_internal(
                normalized_name, limit, tolerance
            )
            
            # Salva no cache
            self.cache.set(cache_key, similar_foods)
            self.logger.log_cache_operation("set", cache_key, True)
            
            # Resultado final
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(food_name, len(similar_foods), duration, True, "Busca concluída")
            
            return {
                "success": True,
                "message": f"Encontrados {len(similar_foods)} alimentos similares",
                "similar_foods": similar_foods,
                "search_time": duration
            }
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(food_name, 0, duration, False, str(e))
            self.logger.error(f"Erro na busca de alimentos similares: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno na busca: {str(e)}",
                "similar_foods": [],
                "search_time": duration
            }
    
    def _find_similar_foods_internal(
        self, 
        food_name: str, 
        limit: int, 
        tolerance: float
    ) -> List[Dict[str, Any]]:
        """
        Busca interna de alimentos similares.
        
        Args:
            food_name: Nome do alimento normalizado
            limit: Limite de resultados
            tolerance: Tolerância de similaridade
            
        Returns:
            Lista de alimentos similares
        """
        food_data = self.food_library.get(food_name, {})
        if not food_data:
            return []
        
        similar_foods = []
        
        # Busca por similaridade nutricional
        for candidate_name, candidate_data in self.food_library.items():
            if candidate_name == food_name:
                continue
            
            # Calcula similaridade nutricional
            nutritional_similarity = self._calculate_nutritional_similarity(
                food_data, candidate_data
            )
            
            # Calcula similaridade de nome
            name_similarity = self._calculate_name_similarity(food_name, candidate_name)
            
            # Score combinado
            combined_score = (nutritional_similarity * 0.7) + (name_similarity * 0.3)
            
            if combined_score >= self.config.get_min_similarity_score():
                similar_foods.append({
                    "name": candidate_name,
                    "nutritional_similarity": round(nutritional_similarity, 3),
                    "name_similarity": round(name_similarity, 3),
                    "combined_score": round(combined_score, 3),
                    "nutritional_data": candidate_data
                })
        
        # Ordena por score combinado
        similar_foods.sort(key=lambda x: x["combined_score"], reverse=True)
        
        # Limita resultados
        return similar_foods[:limit]
    
    def _calculate_nutritional_similarity(
        self, 
        food1_data: Dict[str, Any], 
        food2_data: Dict[str, Any]
    ) -> float:
        """
        Calcula similaridade nutricional entre dois alimentos.
        
        Args:
            food1_data: Dados do primeiro alimento
            food2_data: Dados do segundo alimento
            
        Returns:
            Score de similaridade nutricional (0-1)
        """
        try:
            # Macros principais para comparação
            macros = ["protein", "carbs", "fat", "calories"]
            similarities = []
            
            for macro in macros:
                value1 = food1_data.get(macro, 0)
                value2 = food2_data.get(macro, 0)
                
                if value1 > 0 and value2 > 0:
                    # Calcula similaridade relativa
                    diff = abs(value1 - value2)
                    avg_value = (value1 + value2) / 2
                    similarity = 1 - (diff / avg_value)
                    similarities.append(max(0, similarity))
            
            if similarities:
                return sum(similarities) / len(similarities)
            else:
                return 0.5  # Score neutro se não há dados
            
        except Exception:
            return 0.5
    
    def _calculate_name_similarity(self, name1: str, name2: str) -> float:
        """
        Calcula similaridade entre nomes de alimentos.
        
        Args:
            name1: Primeiro nome
            name2: Segundo nome
            
        Returns:
            Score de similaridade de nome (0-1)
        """
        try:
            # Usa SequenceMatcher para similaridade de strings
            similarity = SequenceMatcher(None, name1.lower(), name2.lower()).ratio()
            
            # Bonus para nomes que contêm palavras em comum
            words1 = set(name1.lower().split())
            words2 = set(name2.lower().split())
            
            if words1 and words2:
                common_words = words1.intersection(words2)
                word_bonus = len(common_words) / max(len(words1), len(words2))
                similarity = max(similarity, word_bonus)
            
            return similarity
            
        except Exception:
            return 0.0
    
    def _normalize_food_name(self, food_name: str) -> str:
        """
        Normaliza o nome do alimento.
        
        Args:
            food_name: Nome do alimento
            
        Returns:
            Nome normalizado
        """
        return food_name.lower().strip()
    
    def find_foods_by_category(
        self, 
        category: str, 
        limit: int = 20
    ) -> Dict[str, Any]:
        """
        Busca alimentos por categoria.
        
        Args:
            category: Categoria dos alimentos
            limit: Limite de resultados
            
        Returns:
            Dicionário com resultado da busca
        """
        start_time = datetime.now()
        
        try:
            self.logger.info(f"Buscando alimentos por categoria: {category}")
            
            # Busca no índice
            category_lower = category.lower()
            matching_foods = []
            
            for food_name in self.food_library.keys():
                if category_lower in food_name.lower():
                    food_data = self.food_library[food_name]
                    matching_foods.append({
                        "name": food_name,
                        "nutritional_data": food_data
                    })
            
            # Ordena por nome
            matching_foods.sort(key=lambda x: x["name"])
            
            # Limita resultados
            result = matching_foods[:limit]
            
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(category, len(result), duration, True, "Busca por categoria concluída")
            
            return {
                "success": True,
                "message": f"Encontrados {len(result)} alimentos na categoria '{category}'",
                "foods": result,
                "search_time": duration
            }
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(category, 0, duration, False, str(e))
            self.logger.error(f"Erro na busca por categoria: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno na busca por categoria: {str(e)}",
                "foods": [],
                "search_time": duration
            }
    
    def find_foods_by_nutritional_profile(
        self, 
        target_profile: Dict[str, float], 
        limit: int = 10,
        tolerance: float = 0.2
    ) -> Dict[str, Any]:
        """
        Busca alimentos por perfil nutricional.
        
        Args:
            target_profile: Perfil nutricional alvo
            limit: Limite de resultados
            tolerance: Tolerância de similaridade
            
        Returns:
            Dicionário com resultado da busca
        """
        start_time = datetime.now()
        
        try:
            self.logger.info("Buscando alimentos por perfil nutricional")
            
            matching_foods = []
            
            for food_name, food_data in self.food_library.items():
                # Calcula similaridade com o perfil alvo
                similarity = self._calculate_profile_similarity(target_profile, food_data)
                
                if similarity >= tolerance:
                    matching_foods.append({
                        "name": food_name,
                        "similarity": round(similarity, 3),
                        "nutritional_data": food_data
                    })
            
            # Ordena por similaridade
            matching_foods.sort(key=lambda x: x["similarity"], reverse=True)
            
            # Limita resultados
            result = matching_foods[:limit]
            
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search("nutritional_profile", len(result), duration, True, "Busca por perfil concluída")
            
            return {
                "success": True,
                "message": f"Encontrados {len(result)} alimentos com perfil similar",
                "foods": result,
                "search_time": duration
            }
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search("nutritional_profile", 0, duration, False, str(e))
            self.logger.error(f"Erro na busca por perfil nutricional: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno na busca por perfil: {str(e)}",
                "foods": [],
                "search_time": duration
            }
    
    def _calculate_profile_similarity(
        self, 
        target_profile: Dict[str, float], 
        food_data: Dict[str, Any]
    ) -> float:
        """
        Calcula similaridade entre perfil alvo e dados do alimento.
        
        Args:
            target_profile: Perfil nutricional alvo
            food_data: Dados do alimento
            
        Returns:
            Score de similaridade (0-1)
        """
        try:
            similarities = []
            
            for macro, target_value in target_profile.items():
                food_value = food_data.get(macro, 0)
                
                if target_value > 0 and food_value > 0:
                    # Calcula similaridade relativa
                    diff = abs(target_value - food_value)
                    avg_value = (target_value + food_value) / 2
                    similarity = 1 - (diff / avg_value)
                    similarities.append(max(0, similarity))
            
            if similarities:
                return sum(similarities) / len(similarities)
            else:
                return 0.0
            
        except Exception:
            return 0.0
    
    def get_food_suggestions(
        self, 
        food_name: str, 
        suggestion_type: str = "all",
        limit: int = 5
    ) -> Dict[str, Any]:
        """
        Obtém sugestões de alimentos.
        
        Args:
            food_name: Nome do alimento
            suggestion_type: Tipo de sugestão (all, similar, category, nutritional)
            limit: Limite de resultados
            
        Returns:
            Dicionário com sugestões
        """
        start_time = datetime.now()
        
        try:
            self.logger.info(f"Obtendo sugestões para: {food_name} (tipo: {suggestion_type})")
            
            suggestions = []
            
            if suggestion_type in ["all", "similar"]:
                # Sugestões por similaridade
                similar_result = self.find_similar_foods(food_name, limit)
                if similar_result["success"]:
                    suggestions.extend(similar_result["similar_foods"])
            
            if suggestion_type in ["all", "category"]:
                # Sugestões por categoria
                category_result = self.find_foods_by_category(food_name, limit)
                if category_result["success"]:
                    suggestions.extend(category_result["foods"])
            
            # Remove duplicatas e limita resultados
            unique_suggestions = []
            seen_names = set()
            
            for suggestion in suggestions:
                name = suggestion.get("name", "")
                if name not in seen_names and name != food_name:
                    unique_suggestions.append(suggestion)
                    seen_names.add(name)
                    
                    if len(unique_suggestions) >= limit:
                        break
            
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(food_name, len(unique_suggestions), duration, True, "Sugestões obtidas")
            
            return {
                "success": True,
                "message": f"Encontradas {len(unique_suggestions)} sugestões",
                "suggestions": unique_suggestions,
                "search_time": duration
            }
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(food_name, 0, duration, False, str(e))
            self.logger.error(f"Erro ao obter sugestões: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno ao obter sugestões: {str(e)}",
                "suggestions": [],
                "search_time": duration
            }
    
    def search_foods(
        self, 
        query: str, 
        search_type: str = "fuzzy",
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        Busca alimentos por query.
        
        Args:
            query: Query de busca
            search_type: Tipo de busca (fuzzy, exact, prefix)
            limit: Limite de resultados
            
        Returns:
            Dicionário com resultado da busca
        """
        start_time = datetime.now()
        
        try:
            self.logger.info(f"Buscando alimentos com query: {query} (tipo: {search_type})")
            
            query_lower = query.lower()
            matching_foods = []
            
            for food_name in self.food_library.keys():
                food_name_lower = food_name.lower()
                
                if search_type == "exact":
                    if query_lower == food_name_lower:
                        matching_foods.append(food_name)
                elif search_type == "prefix":
                    if food_name_lower.startswith(query_lower):
                        matching_foods.append(food_name)
                else:  # fuzzy
                    if query_lower in food_name_lower:
                        # Calcula score de similaridade
                        similarity = self._calculate_name_similarity(query, food_name)
                        matching_foods.append((food_name, similarity))
            
            # Ordena por similaridade se for busca fuzzy
            if search_type == "fuzzy":
                matching_foods.sort(key=lambda x: x[1], reverse=True)
                matching_foods = [food[0] for food in matching_foods]
            
            # Limita resultados
            result = matching_foods[:limit]
            
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(query, len(result), duration, True, "Busca por query concluída")
            
            return {
                "success": True,
                "message": f"Encontrados {len(result)} alimentos",
                "foods": result,
                "search_time": duration
            }
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            self.logger.log_similarity_search(query, 0, duration, False, str(e))
            self.logger.error(f"Erro na busca por query: {e}")
            
            return {
                "success": False,
                "message": f"Erro interno na busca por query: {str(e)}",
                "foods": [],
                "search_time": duration
            }
    
    def get_food_categories(self) -> Dict[str, Any]:
        """
        Retorna categorias de alimentos disponíveis.
        
        Returns:
            Dicionário com categorias
        """
        try:
            categories = set()
            
            for food_name in self.food_library.keys():
                # Extrai categoria do nome (primeira palavra)
                words = food_name.split()
                if words:
                    category = words[0].lower()
                    categories.add(category)
            
            categories_list = sorted(list(categories))
            
            return {
                "success": True,
                "message": f"Encontradas {len(categories_list)} categorias",
                "categories": categories_list
            }
            
        except Exception as e:
            self.logger.error(f"Erro ao obter categorias: {e}")
            return {
                "success": False,
                "message": f"Erro interno ao obter categorias: {str(e)}",
                "categories": []
            }
    
    def rebuild_index(self) -> bool:
        """
        Reconstrói o índice de alimentos.
        
        Returns:
            True se o índice foi reconstruído com sucesso
        """
        try:
            self.logger.info("Reconstruindo índice de alimentos")
            self.food_index = self._build_food_index()
            self.logger.info("Índice de alimentos reconstruído com sucesso")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao reconstruir índice: {e}")
            return False
