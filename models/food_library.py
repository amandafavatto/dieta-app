"""
Classe FoodLibrary - Gerencia a biblioteca de alimentos
"""
import json
import os
from config import Config

class FoodLibrary:
    def __init__(self):
        self.foods = self.load_foods()
        self.next_id = self.get_next_id()
        # Alimentos padrão se não existir arquivo
        if not self.foods:
            self.foods = {
                "frango": {"id": "00001", "prot": 31, "carb": 0, "fat": 3, "kcal": 165, "Refs": ('Almoço', 'Jantar')},
                "arroz": {"id": "00002", "prot": 2, "carb": 28, "fat": 0, "kcal": 130, "Refs": ('Almoço', 'Jantar')},
                "ovo": {"id": "00003", "prot": 6, "carb": 0, "fat": 5, "kcal": 70, "Refs": ('Café da manhã', 'Café da tarde')},
                "banana": {"id": "00004", "prot": 1, "carb": 23, "fat": 0, "kcal": 90, "Refs": ('Pré treino', 'Café da manhã', 'Café da tarde')},
                "aveia": {"id": "00005", "prot": 4, "carb": 19, "fat": 2, "kcal": 100, "Refs": ('Pré treino', 'Café da manhã', 'Café da tarde')},
                "batata_doce": {"id": "00006", "prot": 2, "carb": 20, "fat": 0, "kcal": 86, "Refs": ('Almoço', 'Jantar')},
                "brocolis": {"id": "00007", "prot": 3, "carb": 7, "fat": 0, "kcal": 35, "Refs": ('Almoço', 'Jantar')},
            }
            self.next_id = "00008"
            self.save_foods()

    def load_foods(self):
        """Carrega os alimentos do arquivo JSON"""
        try:
            if os.path.exists(Config.FOOD_LIBRARY_FILE):
                with open(Config.FOOD_LIBRARY_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar biblioteca de alimentos: {e}")
        return {}
    
    def get_next_id(self):
        """Calcula o próximo ID sequencial baseado nos alimentos existentes"""
        if not self.foods:
            return "00001"
        
        # Encontra o maior ID existente
        max_id = 0
        for food_data in self.foods.values():
            if 'id' in food_data:
                try:
                    current_id = int(food_data['id'])
                    max_id = max(max_id, current_id)
                except (ValueError, TypeError):
                    continue
        
        # Retorna o próximo ID formatado com 5 dígitos
        next_id = max_id + 1
        return f"{next_id:05d}"

    def save_foods(self):
        """Salva os alimentos no arquivo JSON"""
        try:
            with open(Config.FOOD_LIBRARY_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.foods, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Erro ao salvar biblioteca de alimentos: {e}")
            return False

    def add_food(self, nome, porcao, kcal, prot, carb, fat, refs):
        """Adiciona um novo alimento à biblioteca"""
        nome_lower = nome.lower().strip()
        if nome_lower in self.foods:
            return False, "Alimento já existe na biblioteca"
        
        # Validação dos dados
        try:
            kcal = float(kcal)
            prot = float(prot)
            carb = float(carb)
            fat = float(fat)
            porcao = float(porcao)
        except ValueError:
            return False, "Valores nutricionais devem ser números válidos"
        
        if kcal < 0 or prot < 0 or carb < 0 or fat < 0 or porcao <= 0:
            return False, "Valores nutricionais devem ser positivos"
        
        # Converte refs para tupla se for lista
        if isinstance(refs, list):
            refs = tuple(refs)
        
        # Atribui o próximo ID sequencial
        food_id = self.next_id
        
        self.foods[nome_lower] = {
            "id": food_id,
            "prot": prot,
            "carb": carb,
            "fat": fat,
            "kcal": kcal,
            "Refs": refs,
            "porcao": porcao
        }
        
        # Atualiza o próximo ID
        self.next_id = self.get_next_id()
        
        if self.save_foods():
            return True, f"Alimento adicionado com sucesso (ID: {food_id})"
        else:
            return False, "Erro ao salvar alimento"

    def get_foods(self):
        """Retorna todos os alimentos da biblioteca"""
        return self.foods

    def get_food(self, nome):
        """Retorna um alimento específico"""
        return self.foods.get(nome.lower().strip())
    
    def get_food_by_id(self, food_id):
        """Retorna um alimento específico pelo ID"""
        for food_name, food_data in self.foods.items():
            if food_data.get('id') == food_id:
                return food_name, food_data
        return None, None
    
    def get_food_id(self, nome):
        """Retorna o ID de um alimento específico"""
        food_data = self.get_food(nome)
        return food_data.get('id') if food_data else None
    
    def get_all_food_ids(self):
        """Retorna todos os IDs dos alimentos"""
        ids = []
        for food_data in self.foods.values():
            if 'id' in food_data:
                ids.append(food_data['id'])
        return sorted(ids)

    def delete_food(self, nome):
        """Remove um alimento da biblioteca"""
        nome_lower = nome.lower().strip()
        if nome_lower in self.foods:
            del self.foods[nome_lower]
            if self.save_foods():
                return True, "Alimento removido com sucesso"
            else:
                return False, "Erro ao salvar alterações"
        return False, "Alimento não encontrado"

    def update_food(self, nome_original, nome_novo, porcao, kcal, prot, carb, fat, refs):
        """Atualiza um alimento existente na biblioteca"""
        nome_original_lower = nome_original.lower().strip()
        nome_novo_lower = nome_novo.lower().strip()
        
        # Verifica se o alimento original existe
        if nome_original_lower not in self.foods:
            return False, "Alimento não encontrado"
        
        # Se o nome mudou, verifica se o novo nome já existe
        if nome_original_lower != nome_novo_lower and nome_novo_lower in self.foods:
            return False, "Já existe um alimento com este nome"
        
        # Validação dos dados
        try:
            kcal = float(kcal)
            prot = float(prot)
            carb = float(carb)
            fat = float(fat)
            porcao = float(porcao)
        except ValueError:
            return False, "Valores nutricionais devem ser números válidos"
        
        if kcal < 0 or prot < 0 or carb < 0 or fat < 0 or porcao <= 0:
            return False, "Valores nutricionais devem ser positivos"
        
        # Converte refs para tupla se for lista
        if isinstance(refs, list):
            refs = tuple(refs)
        
        # Preserva o ID existente
        existing_id = self.foods[nome_original_lower].get('id', self.next_id)
        
        # Remove o alimento original se o nome mudou
        if nome_original_lower != nome_novo_lower:
            del self.foods[nome_original_lower]
        
        # Adiciona/atualiza o alimento com os novos dados
        self.foods[nome_novo_lower] = {
            "id": existing_id,
            "prot": prot,
            "carb": carb,
            "fat": fat,
            "kcal": kcal,
            "Refs": refs,
            "porcao": porcao
        }
        
        if self.save_foods():
            return True, f"Alimento atualizado com sucesso (ID: {existing_id})"
        else:
            return False, "Erro ao salvar alterações"

    # ===== MÉTODOS DE CATEGORIZAÇÃO POR REFEIÇÃO =====
    
    def get_meal_categories(self):
        """Retorna todas as categorias de refeição disponíveis"""
        return [
            "Café da manhã",
            "Lanche da manhã", 
            "Almoço",
            "Lanche da tarde",
            "Jantar",
            "Ceia",
            "Pré treino"
        ]
    
    def get_foods_by_meal(self, meal_name):
        """
        Retorna todos os alimentos disponíveis para uma refeição específica
        
        Args:
            meal_name (str): Nome da refeição (ex: "Café da manhã", "Almoço")
            
        Returns:
            dict: Dicionário com alimentos filtrados por refeição
        """
        if not meal_name:
            return {}
            
        meal_name = meal_name.strip()
        filtered_foods = {}
        
        for food_name, food_data in self.foods.items():
            # Verifica se o alimento tem a refeição especificada
            if 'Refs' in food_data:
                refs = food_data['Refs']
                # Converte para lista se for tupla
                if isinstance(refs, tuple):
                    refs = list(refs)
                
                if meal_name in refs:
                    filtered_foods[food_name] = food_data
                    
        return filtered_foods
    
    def get_food_names_by_meal(self, meal_name):
        """
        Retorna apenas os nomes dos alimentos disponíveis para uma refeição
        
        Args:
            meal_name (str): Nome da refeição
            
        Returns:
            list: Lista com nomes dos alimentos
        """
        foods_by_meal = self.get_foods_by_meal(meal_name)
        return list(foods_by_meal.keys())
    
    def is_food_available_for_meal(self, food_name, meal_name):
        """
        Verifica se um alimento específico está disponível para uma refeição
        
        Args:
            food_name (str): Nome do alimento
            meal_name (str): Nome da refeição
            
        Returns:
            bool: True se o alimento está disponível para a refeição
        """
        food_data = self.get_food(food_name)
        if not food_data or 'Refs' not in food_data:
            return False
            
        refs = food_data['Refs']
        if isinstance(refs, tuple):
            refs = list(refs)
            
        return meal_name.strip() in refs
    
    def get_meal_categories_for_food(self, food_name):
        """
        Retorna todas as refeições onde um alimento específico está disponível
        
        Args:
            food_name (str): Nome do alimento
            
        Returns:
            list: Lista com nomes das refeições
        """
        food_data = self.get_food(food_name)
        if not food_data or 'Refs' not in food_data:
            return []
            
        refs = food_data['Refs']
        if isinstance(refs, tuple):
            refs = list(refs)
            
        return refs
    
    def get_foods_by_multiple_meals(self, meal_names):
        """
        Retorna alimentos que estão disponíveis em qualquer uma das refeições especificadas
        
        Args:
            meal_names (list): Lista com nomes das refeições
            
        Returns:
            dict: Dicionário com alimentos filtrados
        """
        if not meal_names:
            return {}
            
        filtered_foods = {}
        
        for food_name, food_data in self.foods.items():
            if 'Refs' in food_data:
                refs = food_data['Refs']
                if isinstance(refs, tuple):
                    refs = list(refs)
                
                # Verifica se o alimento está disponível em pelo menos uma das refeições
                if any(meal.strip() in refs for meal in meal_names):
                    filtered_foods[food_name] = food_data
                    
        return filtered_foods