"""
Serviço de Substituição de Alimentos
"""
import json
import os
from config import Config
from models.food_library import FoodLibrary

class FoodSubstitutionService:
    def __init__(self):
        self.food_library = FoodLibrary()
        self.substitutions_file = "food_substitutions.json"
        self.substitutions = self.load_substitutions()
    
    def load_substitutions(self):
        """Carrega as substituições do arquivo JSON"""
        try:
            if os.path.exists(self.substitutions_file):
                with open(self.substitutions_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar substituições: {e}")
        return {}
    
    def save_substitutions(self):
        """Salva as substituições no arquivo JSON"""
        try:
            with open(self.substitutions_file, 'w', encoding='utf-8') as f:
                json.dump(self.substitutions, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Erro ao salvar substituições: {e}")
            return False
    
    def add_substitution(self, original_food, substitute_food, ratio, description=""):
        """Adiciona uma substituição entre dois alimentos"""
        try:
            original_food_lower = original_food.lower().strip()
            substitute_food_lower = substitute_food.lower().strip()
            
            # Verifica se ambos os alimentos existem na biblioteca
            if not self.food_library.get_food(original_food_lower):
                return False, f"Alimento original '{original_food}' não encontrado na biblioteca"
            
            if not self.food_library.get_food(substitute_food_lower):
                return False, f"Alimento substituto '{substitute_food}' não encontrado na biblioteca"
            
            # Valida o ratio
            try:
                ratio = float(ratio)
                if ratio <= 0:
                    return False, "Ratio deve ser um número positivo"
            except ValueError:
                return False, "Ratio deve ser um número válido"
            
            # Inicializa a lista de substituições para o alimento original se não existir
            if original_food_lower not in self.substitutions:
                self.substitutions[original_food_lower] = {"substitutions": []}
            
            # Verifica se a substituição já existe
            existing_substitutions = self.substitutions[original_food_lower]["substitutions"]
            for sub in existing_substitutions:
                if sub["food_name"] == substitute_food_lower:
                    return False, f"Substituição para '{substitute_food}' já existe"
            
            # Adiciona a nova substituição
            new_substitution = {
                "food_name": substitute_food_lower,
                "ratio": ratio,
                "description": description.strip()
            }
            
            existing_substitutions.append(new_substitution)
            
            if self.save_substitutions():
                return True, f"Substituição adicionada com sucesso: {original_food} → {substitute_food}"
            else:
                return False, "Erro ao salvar substituição"
                
        except Exception as e:
            return False, f"Erro ao adicionar substituição: {str(e)}"
    
    def remove_substitution(self, original_food, substitute_food):
        """Remove uma substituição específica"""
        try:
            original_food_lower = original_food.lower().strip()
            substitute_food_lower = substitute_food.lower().strip()
            
            if original_food_lower not in self.substitutions:
                return False, f"Não há substituições configuradas para '{original_food}'"
            
            substitutions_list = self.substitutions[original_food_lower]["substitutions"]
            
            # Remove a substituição específica
            original_length = len(substitutions_list)
            substitutions_list[:] = [sub for sub in substitutions_list if sub["food_name"] != substitute_food_lower]
            
            if len(substitutions_list) == original_length:
                return False, f"Substituição '{substitute_food}' não encontrada para '{original_food}'"
            
            # Se não há mais substituições, remove a entrada completamente
            if not substitutions_list:
                del self.substitutions[original_food_lower]
            
            if self.save_substitutions():
                return True, f"Substituição removida com sucesso: {original_food} → {substitute_food}"
            else:
                return False, "Erro ao salvar alterações"
                
        except Exception as e:
            return False, f"Erro ao remover substituição: {str(e)}"
    
    def get_substitutions(self, food_name):
        """Retorna todas as substituições para um alimento"""
        food_name_lower = food_name.lower().strip()
        return self.substitutions.get(food_name_lower, {}).get("substitutions", [])
    
    def get_all_substitutions(self):
        """Retorna todas as substituições configuradas"""
        return self.substitutions
    
    def calculate_substitution(self, original_food, original_quantity, substitute_food):
        """Calcula a quantidade equivalente do alimento substituto"""
        try:
            original_food_lower = original_food.lower().strip()
            substitute_food_lower = substitute_food.lower().strip()
            
            # Busca a substituição
            substitutions = self.get_substitutions(original_food_lower)
            substitution_data = None
            
            for sub in substitutions:
                if sub["food_name"] == substitute_food_lower:
                    substitution_data = sub
                    break
            
            if not substitution_data:
                return None, f"Não há substituição configurada entre '{original_food}' e '{substitute_food}'"
            
            # Calcula a quantidade equivalente
            ratio = substitution_data["ratio"]
            equivalent_quantity = original_quantity * ratio
            
            # Busca os dados nutricionais do alimento substituto
            substitute_food_data = self.food_library.get_food(substitute_food_lower)
            if not substitute_food_data:
                return None, f"Alimento substituto '{substitute_food}' não encontrado na biblioteca"
            
            # Calcula os macros equivalentes
            equivalent_macros = {
                "kcal": round(substitute_food_data["kcal"] * equivalent_quantity / 100, 1),
                "prot": round(substitute_food_data["prot"] * equivalent_quantity / 100, 1),
                "carb": round(substitute_food_data["carb"] * equivalent_quantity / 100, 1),
                "fat": round(substitute_food_data["fat"] * equivalent_quantity / 100, 1)
            }
            
            return {
                "original_food": original_food,
                "original_quantity": original_quantity,
                "substitute_food": substitute_food,
                "substitute_quantity": round(equivalent_quantity, 1),
                "ratio": ratio,
                "description": substitution_data["description"],
                "equivalent_macros": equivalent_macros
            }, None
            
        except Exception as e:
            return None, f"Erro ao calcular substituição: {str(e)}"
    
    def find_similar_foods(self, food_name, tolerance_percent=20):
        """Encontra alimentos com macros similares para sugerir substituições"""
        try:
            target_food = self.food_library.get_food(food_name)
            if not target_food:
                return [], f"Alimento '{food_name}' não encontrado"
            
            target_macros = {
                "kcal": target_food["kcal"],
                "prot": target_food["prot"],
                "carb": target_food["carb"],
                "fat": target_food["fat"]
            }
            
            similar_foods = []
            all_foods = self.food_library.get_foods()
            
            for food_key, food_data in all_foods.items():
                if food_key == food_name.lower().strip():
                    continue  # Pula o próprio alimento
                
                # Calcula a diferença percentual para cada macro
                kcal_diff = abs(food_data["kcal"] - target_macros["kcal"]) / target_macros["kcal"] * 100
                prot_diff = abs(food_data["prot"] - target_macros["prot"]) / max(target_macros["prot"], 1) * 100
                carb_diff = abs(food_data["carb"] - target_macros["carb"]) / max(target_macros["carb"], 1) * 100
                fat_diff = abs(food_data["fat"] - target_macros["fat"]) / max(target_macros["fat"], 1) * 100
                
                # Calcula a média das diferenças
                avg_diff = (kcal_diff + prot_diff + carb_diff + fat_diff) / 4
                
                if avg_diff <= tolerance_percent:
                    # Calcula o ratio baseado nas calorias
                    ratio = target_macros["kcal"] / food_data["kcal"] if food_data["kcal"] > 0 else 1
                    
                    similar_foods.append({
                        "food_name": food_key,
                        "ratio": round(ratio, 2),
                        "similarity_score": round(100 - avg_diff, 1),
                        "macros": food_data,
                        "description": f"Similaridade: {round(100 - avg_diff, 1)}%"
                    })
            
            # Ordena por similaridade
            similar_foods.sort(key=lambda x: x["similarity_score"], reverse=True)
            
            return similar_foods[:10], None  # Retorna os 10 mais similares
            
        except Exception as e:
            return [], f"Erro ao encontrar alimentos similares: {str(e)}"
    
    # ===== MÉTODOS COM CATEGORIZAÇÃO POR REFEIÇÃO =====
    
    def get_substitutions_by_meal(self, original_food, meal_name):
        """
        Retorna substituições disponíveis para um alimento específico em uma refeição
        
        Args:
            original_food (str): Nome do alimento original
            meal_name (str): Nome da refeição
            
        Returns:
            list: Lista de substituições filtradas por refeição
        """
        try:
            # Obtém todas as substituições para o alimento
            all_substitutions = self.get_substitutions(original_food)
            
            # Filtra apenas as que estão disponíveis para a refeição especificada
            meal_substitutions = []
            
            for substitution in all_substitutions:
                substitute_food = substitution["food_name"]
                
                # Verifica se o alimento substituto está disponível para a refeição
                if self.food_library.is_food_available_for_meal(substitute_food, meal_name):
                    meal_substitutions.append(substitution)
            
            return meal_substitutions
            
        except Exception as e:
            print(f"Erro ao obter substituições por refeição: {e}")
            return []
    
    def find_similar_foods_by_meal(self, food_name, meal_name, tolerance_percent=20):
        """
        Encontra alimentos similares disponíveis para uma refeição específica
        
        Args:
            food_name (str): Nome do alimento original
            meal_name (str): Nome da refeição
            tolerance_percent (int): Tolerância percentual para similaridade
            
        Returns:
            tuple: (lista de alimentos similares, erro)
        """
        try:
            # Primeiro verifica se o alimento original está disponível para a refeição
            if not self.food_library.is_food_available_for_meal(food_name, meal_name):
                return [], f"Alimento '{food_name}' não está disponível para '{meal_name}'"
            
            # Obtém alimentos similares sem filtro de refeição
            similar_foods, error = self.find_similar_foods(food_name, tolerance_percent)
            
            if error:
                return [], error
            
            # Filtra apenas os que estão disponíveis para a refeição especificada
            meal_similar_foods = []
            
            for food in similar_foods:
                substitute_food = food["food_name"]
                
                if self.food_library.is_food_available_for_meal(substitute_food, meal_name):
                    meal_similar_foods.append(food)
            
            return meal_similar_foods, None
            
        except Exception as e:
            return [], f"Erro ao encontrar alimentos similares por refeição: {str(e)}"
    
    def suggest_substitutions_by_meal(self, original_food, meal_name, max_suggestions=5):
        """
        Sugere substituições para um alimento em uma refeição específica
        
        Args:
            original_food (str): Nome do alimento original
            meal_name (str): Nome da refeição
            max_suggestions (int): Número máximo de sugestões
            
        Returns:
            dict: Dicionário com sugestões organizadas
        """
        try:
            suggestions = {
                "original_food": original_food,
                "meal_name": meal_name,
                "configured_substitutions": [],
                "similar_foods": [],
                "meal_available_foods": []
            }
            
            # 1. Substituições configuradas para a refeição
            configured_subs = self.get_substitutions_by_meal(original_food, meal_name)
            suggestions["configured_substitutions"] = configured_subs[:max_suggestions]
            
            # 2. Alimentos similares para a refeição
            similar_foods, error = self.find_similar_foods_by_meal(original_food, meal_name)
            if not error:
                suggestions["similar_foods"] = similar_foods[:max_suggestions]
            
            # 3. Todos os alimentos disponíveis para a refeição (como fallback)
            meal_foods = self.food_library.get_food_names_by_meal(meal_name)
            # Remove o próprio alimento da lista
            meal_foods = [food for food in meal_foods if food != original_food.lower().strip()]
            suggestions["meal_available_foods"] = meal_foods[:max_suggestions]
            
            return suggestions
            
        except Exception as e:
            return {
                "original_food": original_food,
                "meal_name": meal_name,
                "error": f"Erro ao sugerir substituições: {str(e)}",
                "configured_substitutions": [],
                "similar_foods": [],
                "meal_available_foods": []
            }
    
    def validate_substitution_for_meal(self, original_food, substitute_food, meal_name):
        """
        Valida se uma substituição é válida para uma refeição específica
        
        Args:
            original_food (str): Nome do alimento original
            substitute_food (str): Nome do alimento substituto
            meal_name (str): Nome da refeição
            
        Returns:
            tuple: (é_válida, mensagem)
        """
        try:
            # Verifica se o alimento original está disponível para a refeição
            if not self.food_library.is_food_available_for_meal(original_food, meal_name):
                return False, f"Alimento original '{original_food}' não está disponível para '{meal_name}'"
            
            # Verifica se o alimento substituto está disponível para a refeição
            if not self.food_library.is_food_available_for_meal(substitute_food, meal_name):
                return False, f"Alimento substituto '{substitute_food}' não está disponível para '{meal_name}'"
            
            # Verifica se existe substituição configurada
            substitutions = self.get_substitutions(original_food)
            substitution_exists = any(sub["food_name"] == substitute_food.lower().strip() for sub in substitutions)
            
            if not substitution_exists:
                return False, f"Não há substituição configurada entre '{original_food}' e '{substitute_food}'"
            
            return True, "Substituição válida para a refeição"
            
        except Exception as e:
            return False, f"Erro ao validar substituição: {str(e)}"
    
    def calculate_equivalent_quantity_by_macros(self, original_food, original_quantity, substitute_food, target_macros=None):
        """
        Calcula a quantidade equivalente do alimento substituto baseada nos macros do alimento original
        
        Args:
            original_food (str): Nome do alimento original
            original_quantity (float): Quantidade do alimento original em gramas
            substitute_food (str): Nome do alimento substituto
            target_macros (dict): Macros alvo (se None, usa os macros do alimento original)
            
        Returns:
            tuple: (resultado, erro)
        """
        try:
            # Busca dados do alimento original
            original_data = self.food_library.get_food(original_food.lower().strip())
            if not original_data:
                return None, f"Alimento original '{original_food}' não encontrado"
            
            # Busca dados do alimento substituto
            substitute_data = self.food_library.get_food(substitute_food.lower().strip())
            if not substitute_data:
                return None, f"Alimento substituto '{substitute_food}' não encontrado"
            
            # Calcula macros do alimento original para a quantidade especificada
            original_macros = {
                "kcal": (original_data["kcal"] * original_quantity) / 100,
                "prot": (original_data["prot"] * original_quantity) / 100,
                "carb": (original_data["carb"] * original_quantity) / 100,
                "fat": (original_data["fat"] * original_quantity) / 100
            }
            
            # Usa macros alvo se fornecidos, senão usa os macros do alimento original
            if target_macros:
                target_kcal = target_macros.get("kcal", original_macros["kcal"])
                target_prot = target_macros.get("prot", original_macros["prot"])
                target_carb = target_macros.get("carb", original_macros["carb"])
                target_fat = target_macros.get("fat", original_macros["fat"])
            else:
                target_kcal = original_macros["kcal"]
                target_prot = original_macros["prot"]
                target_carb = original_macros["carb"]
                target_fat = original_macros["fat"]
            
            # Calcula a quantidade equivalente baseada nas calorias (método principal)
            if substitute_data["kcal"] > 0:
                equivalent_quantity_by_calories = (target_kcal * 100) / substitute_data["kcal"]
            else:
                equivalent_quantity_by_calories = original_quantity
            
            # Calcula macros equivalentes para a quantidade calculada
            equivalent_macros = {
                "kcal": round((substitute_data["kcal"] * equivalent_quantity_by_calories) / 100, 1),
                "prot": round((substitute_data["prot"] * equivalent_quantity_by_calories) / 100, 1),
                "carb": round((substitute_data["carb"] * equivalent_quantity_by_calories) / 100, 1),
                "fat": round((substitute_data["fat"] * equivalent_quantity_by_calories) / 100, 1)
            }
            
            # Calcula diferenças percentuais dos macros
            macro_differences = {
                "kcal_diff": abs(equivalent_macros["kcal"] - target_kcal) / max(target_kcal, 1) * 100,
                "prot_diff": abs(equivalent_macros["prot"] - target_prot) / max(target_prot, 1) * 100,
                "carb_diff": abs(equivalent_macros["carb"] - target_carb) / max(target_carb, 1) * 100,
                "fat_diff": abs(equivalent_macros["fat"] - target_fat) / max(target_fat, 1) * 100
            }
            
            # Calcula média das diferenças
            avg_difference = (macro_differences["kcal_diff"] + macro_differences["prot_diff"] + 
                           macro_differences["carb_diff"] + macro_differences["fat_diff"]) / 4
            
            return {
                "original_food": original_food,
                "original_quantity": original_quantity,
                "original_macros": original_macros,
                "substitute_food": substitute_food,
                "substitute_quantity": round(equivalent_quantity_by_calories, 1),
                "equivalent_macros": equivalent_macros,
                "target_macros": {
                    "kcal": target_kcal,
                    "prot": target_prot,
                    "carb": target_carb,
                    "fat": target_fat
                },
                "macro_differences": macro_differences,
                "avg_difference_percent": round(avg_difference, 1),
                "compatibility_score": round(max(0, 100 - avg_difference), 1)
            }, None
            
        except Exception as e:
            return None, f"Erro ao calcular quantidade equivalente: {str(e)}"
    
    def get_meal_category_substitutions(self, original_food, meal_name, max_suggestions=5):
        """
        Retorna substituições de alimentos da mesma categoria de refeição
        
        Args:
            original_food (str): Nome do alimento original
            meal_name (str): Nome da refeição
            max_suggestions (int): Número máximo de sugestões
            
        Returns:
            list: Lista de substituições da mesma categoria
        """
        try:
            # Busca todos os alimentos disponíveis para a refeição
            meal_foods = self.food_library.get_foods_by_meal(meal_name)
            
            if not meal_foods:
                return []
            
            # Remove o próprio alimento da lista
            meal_foods = {k: v for k, v in meal_foods.items() if k != original_food.lower().strip()}
            
            substitutions = []
            
            for food_name, food_data in meal_foods.items():
                # Calcula compatibilidade baseada em macros similares
                original_data = self.food_library.get_food(original_food.lower().strip())
                if not original_data:
                    continue
                
                # Calcula diferença percentual dos macros por 100g
                kcal_diff = abs(food_data["kcal"] - original_data["kcal"]) / max(original_data["kcal"], 1) * 100
                prot_diff = abs(food_data["prot"] - original_data["prot"]) / max(original_data["prot"], 1) * 100
                carb_diff = abs(food_data["carb"] - original_data["carb"]) / max(original_data["carb"], 1) * 100
                fat_diff = abs(food_data["fat"] - original_data["fat"]) / max(original_data["fat"], 1) * 100
                
                # Calcula média das diferenças
                avg_diff = (kcal_diff + prot_diff + carb_diff + fat_diff) / 4
                
                # Calcula score de compatibilidade
                compatibility_score = max(0, 100 - avg_diff)
                
                substitutions.append({
                    "food_name": food_name,
                    "compatibility_score": round(compatibility_score, 1),
                    "macro_differences": {
                        "kcal_diff": round(kcal_diff, 1),
                        "prot_diff": round(prot_diff, 1),
                        "carb_diff": round(carb_diff, 1),
                        "fat_diff": round(fat_diff, 1)
                    },
                    "description": f"Alimento da mesma categoria ({meal_name}) - Compatibilidade: {round(compatibility_score, 1)}%"
                })
            
            # Ordena por compatibilidade
            substitutions.sort(key=lambda x: x["compatibility_score"], reverse=True)
            
            return substitutions[:max_suggestions]
            
        except Exception as e:
            print(f"Erro ao obter substituições por categoria: {e}")
            return []
    
    def substituir_alimento(self, alimento_origem, alimento_destino, qtd_origem):
        """
        Nova lógica de substituição baseada em macros por grama
        
        Args:
            alimento_origem (dict): Dados do alimento original
            alimento_destino (dict): Dados do alimento destino
            qtd_origem (float): Quantidade do alimento original em gramas
            
        Returns:
            dict: Resultado da substituição com macros calculados
        """
        try:
            # Normaliza origem - calcula macros por grama
            kcal_o_g = alimento_origem["kcal"] / alimento_origem["porcao"]
            prot_o_g = alimento_origem["prot"] / alimento_origem["porcao"]
            carb_o_g = alimento_origem["carb"] / alimento_origem["porcao"]
            fat_o_g = alimento_origem["fat"] / alimento_origem["porcao"]

            # Total que queremos atingir
            kcal_alvo = kcal_o_g * qtd_origem
            prot_alvo = prot_o_g * qtd_origem
            carb_alvo = carb_o_g * qtd_origem
            fat_alvo = fat_o_g * qtd_origem

            # Normaliza destino - calcula macros por grama
            kcal_d_g = alimento_destino["kcal"] / alimento_destino["porcao"]
            prot_d_g = alimento_destino["prot"] / alimento_destino["porcao"]
            carb_d_g = alimento_destino["carb"] / alimento_destino["porcao"]
            fat_d_g = alimento_destino["fat"] / alimento_destino["porcao"]

            # Converte com base nas calorias
            qtd_destino = kcal_alvo / kcal_d_g if kcal_d_g > 0 else qtd_origem

            # Macros finais
            prot_final = prot_d_g * qtd_destino
            carb_final = carb_d_g * qtd_destino
            fat_final = fat_d_g * qtd_destino
            kcal_final = kcal_d_g * qtd_destino

            return {
                "qtd_substituta_g": round(qtd_destino, 1),
                "kcal": round(kcal_final, 1),
                "prot": round(prot_final, 1),
                "carb": round(carb_final, 1),
                "fat": round(fat_final, 1),
                "target": {
                    "kcal": round(kcal_alvo, 1),
                    "prot": round(prot_alvo, 1),
                    "carb": round(carb_alvo, 1),
                    "fat": round(fat_alvo, 1),
                },
                "original": {
                    "kcal": round(kcal_alvo, 1),
                    "prot": round(prot_alvo, 1),
                    "carb": round(carb_alvo, 1),
                    "fat": round(fat_alvo, 1),
                }
            }
            
        except Exception as e:
            print(f"Erro na substituição de alimento: {e}")
            return None
    
    def calculate_substitution_with_new_logic(self, original_food_name, substitute_food_name, original_quantity):
        """
        Calcula substituição usando a nova lógica baseada em macros por grama
        
        Args:
            original_food_name (str): Nome do alimento original
            substitute_food_name (str): Nome do alimento substituto
            original_quantity (float): Quantidade do alimento original em gramas
            
        Returns:
            tuple: (resultado, erro)
        """
        try:
            # Busca dados dos alimentos na biblioteca
            original_data = self.food_library.get_food(original_food_name.lower().strip())
            if not original_data:
                return None, f"Alimento original '{original_food_name}' não encontrado"
            
            substitute_data = self.food_library.get_food(substitute_food_name.lower().strip())
            if not substitute_data:
                return None, f"Alimento substituto '{substitute_food_name}' não encontrado"
            
            # Aplica a nova lógica de substituição
            resultado = self.substituir_alimento(original_data, substitute_data, original_quantity)
            
            if not resultado:
                return None, "Erro ao calcular substituição"
            
            # Adiciona informações extras
            resultado["original_food"] = original_food_name
            resultado["substitute_food"] = substitute_food_name
            resultado["original_quantity"] = original_quantity
            
            # Calcula diferenças percentuais para compatibilidade
            kcal_diff = abs(resultado["kcal"] - resultado["target"]["kcal"]) / max(resultado["target"]["kcal"], 1) * 100
            prot_diff = abs(resultado["prot"] - resultado["target"]["prot"]) / max(resultado["target"]["prot"], 1) * 100
            carb_diff = abs(resultado["carb"] - resultado["target"]["carb"]) / max(resultado["target"]["carb"], 1) * 100
            fat_diff = abs(resultado["fat"] - resultado["target"]["fat"]) / max(resultado["target"]["fat"], 1) * 100
            
            avg_diff = (kcal_diff + prot_diff + carb_diff + fat_diff) / 4
            compatibility_score = max(0, 100 - avg_diff)
            
            resultado["compatibility_score"] = round(compatibility_score, 1)
            resultado["macro_differences"] = {
                "kcal_diff": round(kcal_diff, 1),
                "prot_diff": round(prot_diff, 1),
                "carb_diff": round(carb_diff, 1),
                "fat_diff": round(fat_diff, 1)
            }
            
            return resultado, None
            
        except Exception as e:
            return None, f"Erro ao calcular substituição: {str(e)}"