"""
Serviço de Adição Automática de Alimentos
Responsável por identificar e adicionar automaticamente novos alimentos à biblioteca
"""

import json
import re
import os
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from services.api_service import ApiService
from services.macro_validation_service import MacroValidationService
from models.food_library import FoodLibrary

class AutoFoodAdditionService:
    """Serviço para adição automática de alimentos à biblioteca"""
    
    def __init__(self):
        self.api_service = ApiService()
        self.food_library = FoodLibrary()
        self.macro_validation_service = MacroValidationService()
        self.log_file = "logs/auto_food_addition.log"
        
        # Cria o diretório de logs se não existir
        os.makedirs("logs", exist_ok=True)
    
    def log_message(self, message: str, level: str = "INFO"):
        """Registra mensagem no log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_entry)
        except Exception as e:
            print(f"Erro ao escrever no log: {e}")
    
    def extract_foods_from_meal_plan(self, meal_plan_text: str) -> List[Dict]:
        """
        Extrai alimentos do plano alimentar que não estão na biblioteca
        """
        self.log_message("Iniciando extração de alimentos do plano alimentar")
        
        try:
            # Obtém lista de alimentos da biblioteca
            library_foods = self.food_library.get_foods()
            library_names = {name.lower() for name in library_foods.keys()}
            
            # Cria um mapeamento de IDs para nomes de alimentos
            id_to_food_name = {}
            for food_name, food_data in library_foods.items():
                food_id = food_data.get('id')
                if food_id:
                    id_to_food_name[food_id] = food_name.lower()
            
            # Padrões para extrair alimentos do texto
            food_patterns = [
                r'•\s*\[([^\]]*)\]\s*([^-\n]+?)\s*\([^)]+\)',  # • [ID] Alimento (porção)
                r'•\s*([^-\n]+?)\s*\([^)]+\)',  # • Alimento (porção) - sem ID
                r'-\s*([^-\n]+?)\s*\([^)]+\)',   # - Alimento (porção)
                r'(\d+\.\s*)?([^-\n]+?)\s*\([^)]+\)',  # 1. Alimento (porção)
                r'([A-Za-zÀ-ÿ\s]+?)\s*\([^)]+\)',     # Alimento (porção)
            ]
            
            extracted_foods = []
            lines = meal_plan_text.split('\n')
            
            for line in lines:
                line = line.strip()
                if not line or len(line) < 5:
                    continue
                
                # Verifica se a linha contém um ID de alimento existente
                id_match = re.search(r'•\s*\[([^\]]*)\]\s*([^-\n]+?)\s*\([^)]+\)', line)
                if id_match:
                    food_id = id_match.group(1).strip()
                    food_name_with_id = id_match.group(2).strip()
                    
                    # Se o ID existe na biblioteca, pula esta linha completamente
                    if food_id in id_to_food_name:
                        self.log_message(f"Pulando linha com alimento existente: [{food_id}] {food_name_with_id}")
                        continue
                
                for pattern in food_patterns:
                    matches = re.findall(pattern, line, re.IGNORECASE)
                    for match in matches:
                        if isinstance(match, tuple):
                            food_name = match[-1].strip()  # Pega o último elemento da tupla
                        else:
                            food_name = match.strip()
                        
                        # Limpa o nome do alimento
                        food_name = self._clean_food_name(food_name)
                        
                        # Pula se o nome contém ID (já está na biblioteca)
                        if '[' in food_name and ']' in food_name:
                            continue
                        
                        if (food_name and 
                            len(food_name) > 2 and 
                            food_name.lower() not in library_names and
                            not self._is_common_word(food_name)):
                            
                            # Verifica se já foi extraído
                            if not any(f['name'].lower() == food_name.lower() for f in extracted_foods):
                                extracted_foods.append({
                                    'name': food_name,
                                    'source_line': line,
                                    'extraction_method': 'pattern_match'
                                })
            
            self.log_message(f"Extraídos {len(extracted_foods)} alimentos únicos")
            return extracted_foods
            
        except Exception as e:
            self.log_message(f"Erro na extração de alimentos: {str(e)}", "ERROR")
            return []
    
    def _clean_food_name(self, name: str) -> str:
        """Limpa o nome do alimento"""
        # Remove caracteres especiais e números no início
        name = re.sub(r'^\d+\.?\s*', '', name)  # Remove números no início
        name = re.sub(r'^[•\-*]\s*', '', name)  # Remove marcadores
        name = name.strip()
        
        # Remove informações de porção que podem estar no nome
        name = re.sub(r'\s*\([^)]*porção[^)]*\)', '', name, flags=re.IGNORECASE)
        name = re.sub(r'\s*\([^)]*\d+[gml][^)]*\)', '', name, flags=re.IGNORECASE)
        name = re.sub(r'\s*\([^)]*\d+\s*unidade[^)]*\)', '', name, flags=re.IGNORECASE)
        
        # Remove IDs que possam ter sido capturados incorretamente
        name = re.sub(r'\[[^\]]*\]', '', name)  # Remove [ID]
        
        # Remove informações nutricionais que possam estar no nome
        name = re.sub(r'\s*-\s*kcal:\s*\d+.*$', '', name, flags=re.IGNORECASE)
        name = re.sub(r'\s*\|\s*proteina:\s*\d+.*$', '', name, flags=re.IGNORECASE)
        
        return name.strip()
    
    def _is_common_word(self, word: str) -> bool:
        """Verifica se é uma palavra comum que não deve ser considerada alimento"""
        common_words = {
            'kcal', 'proteina', 'carboidrato', 'gordura', 'fibra', 'sodio',
            'caloria', 'calorias', 'grama', 'gramas', 'ml', 'litro',
            'refeição', 'lanche', 'café', 'almoço', 'jantar', 'desjejum',
            'manhã', 'tarde', 'noite', 'total', 'soma', 'média'
        }
        return word.lower() in common_words
    
    def _is_food_id_in_library(self, food_id: str) -> bool:
        """Verifica se um ID de alimento existe na biblioteca"""
        library_foods = self.food_library.get_foods()
        for food_name, food_data in library_foods.items():
            if food_data.get('id') == food_id:
                return True
        return False
    
    def get_food_nutrition_with_ai(self, food_name: str) -> Optional[Dict]:
        """
        Obtém informações nutricionais de um alimento usando IA
        """
        self.log_message(f"Obtendo informações nutricionais para: {food_name}")
        
        if not self.api_service.is_api_available():
            self.log_message("API não disponível para obter informações nutricionais", "WARNING")
            return None
        
        try:
            prompt = f"""
            Forneça informações nutricionais detalhadas para o alimento "{food_name}".
            
            Responda APENAS no formato JSON abaixo, sem texto adicional:
            {{
                "nome": "{food_name}",
                "porcao": "100g",
                "kcal": número_de_calorias,
                "prot": número_de_proteínas_em_gramas,
                "carb": número_de_carboidratos_em_gramas,
                "fat": número_de_gorduras_em_gramas,
                "refs": ["lista", "de", "refeições", "recomendadas"]
            }}
            
            IMPORTANTE: O campo "refs" deve conter uma lista das refeições onde este alimento é apropriado.
            Use apenas estas opções: "Café da manhã", "Lanche da manhã", "Almoço", "Lanche da tarde", "Jantar", "Ceia", "Pré treino"
            
            Exemplos de associação por tipo de alimento:
            - Grãos/cereais: ["Café da manhã", "Almoço", "Jantar"]
            - Frutas: ["Café da manhã", "Lanche da manhã", "Lanche da tarde", "Pré treino"]
            - Proteínas: ["Almoço", "Jantar"]
            - Vegetais: ["Almoço", "Jantar"]
            - Oleaginosas: ["Lanche da manhã", "Lanche da tarde", "Ceia"]
            
            Use valores realistas baseados em dados nutricionais brasileiros.
            """
            
            system_instruction = """
            Você é um especialista em nutrição brasileira. 
            Forneça informações nutricionais precisas e realistas.
            Use sempre o formato JSON solicitado.
            
            CRÍTICO: O campo "refs" deve ser uma lista de refeições onde o alimento é apropriado.
            NUNCA use informações de fonte ou referência no campo "refs".
            Use apenas os nomes das refeições: "Café da manhã", "Lanche da manhã", "Almoço", "Lanche da tarde", "Jantar", "Ceia", "Pré treino"
            """
            
            response, error = self.api_service.generate_meal_plan_with_ai(prompt, system_instruction)
            
            if response and not error:
                # Tenta extrair JSON da resposta
                json_match = re.search(r'\{[^}]*\}', response)
                if json_match:
                    try:
                        nutrition_data = json.loads(json_match.group())
                        
                        # Valida os dados
                        required_fields = ['nome', 'porcao', 'kcal', 'prot', 'carb', 'fat']
                        if all(field in nutrition_data for field in required_fields):
                            # Valida e corrige o campo refs se necessário
                            nutrition_data = self._validate_and_fix_refs_field(nutrition_data)
                            self.log_message(f"Informações nutricionais obtidas para: {food_name}")
                            return nutrition_data
                        else:
                            self.log_message(f"Dados nutricionais incompletos para: {food_name}", "WARNING")
                    except json.JSONDecodeError:
                        self.log_message(f"Erro ao decodificar JSON para: {food_name}", "ERROR")
                else:
                    self.log_message(f"Resposta da IA não contém JSON válido para: {food_name}", "WARNING")
            else:
                self.log_message(f"Erro da IA para {food_name}: {error}", "ERROR")
                
        except Exception as e:
            self.log_message(f"Erro ao obter informações nutricionais para {food_name}: {str(e)}", "ERROR")
        
        return None
    
    def _validate_and_fix_refs_field(self, nutrition_data: Dict) -> Dict:
        """
        Valida e corrige o campo refs para garantir que contenha apenas refeições válidas
        """
        valid_meals = [
            "Café da manhã", "Lanche da manhã", "Almoço", 
            "Lanche da tarde", "Jantar", "Ceia", "Pré treino"
        ]
        
        refs = nutrition_data.get('refs', [])
        
        # Se refs é uma string, converte para lista
        if isinstance(refs, str):
            # Se contém informações de fonte, substitui por refeições padrão
            if any(keyword in refs.lower() for keyword in ['fonte', 'tabela', 'taco', 'composição']):
                # Define refeições padrão baseado no tipo de alimento
                food_name = nutrition_data.get('nome', '').lower()
                if any(grain in food_name for grain in ['arroz', 'feijão', 'macarrão', 'quinoa', 'aveia']):
                    refs = ["Almoço", "Jantar"]
                elif any(fruit in food_name for fruit in ['banana', 'maçã', 'laranja', 'uva', 'morango']):
                    refs = ["Café da manhã", "Lanche da manhã", "Lanche da tarde", "Pré treino"]
                elif any(protein in food_name for protein in ['frango', 'carne', 'peixe', 'ovo', 'queijo']):
                    refs = ["Almoço", "Jantar"]
                elif any(vegetable in food_name for vegetable in ['brócolis', 'cenoura', 'alface', 'tomate']):
                    refs = ["Almoço", "Jantar"]
                elif any(nut in food_name for nut in ['amendoim', 'castanha', 'nozes', 'amêndoas']):
                    refs = ["Lanche da manhã", "Lanche da tarde", "Ceia"]
                else:
                    refs = ["Almoço", "Jantar"]  # Padrão geral
            else:
                refs = [refs]
        
        # Se refs é uma lista, filtra apenas refeições válidas
        if isinstance(refs, list):
            valid_refs = [meal for meal in refs if meal in valid_meals]
            if not valid_refs:  # Se nenhuma refeição válida foi encontrada
                # Define refeições padrão baseado no tipo de alimento
                food_name = nutrition_data.get('nome', '').lower()
                if any(grain in food_name for grain in ['arroz', 'feijão', 'macarrão', 'quinoa', 'aveia']):
                    valid_refs = ["Almoço", "Jantar"]
                elif any(fruit in food_name for fruit in ['banana', 'maçã', 'laranja', 'uva', 'morango']):
                    valid_refs = ["Café da manhã", "Lanche da manhã", "Lanche da tarde", "Pré treino"]
                elif any(protein in food_name for protein in ['frango', 'carne', 'peixe', 'ovo', 'queijo']):
                    valid_refs = ["Almoço", "Jantar"]
                elif any(vegetable in food_name for vegetable in ['brócolis', 'cenoura', 'alface', 'tomate']):
                    valid_refs = ["Almoço", "Jantar"]
                elif any(nut in food_name for nut in ['amendoim', 'castanha', 'nozes', 'amêndoas']):
                    valid_refs = ["Lanche da manhã", "Lanche da tarde", "Ceia"]
                else:
                    valid_refs = ["Almoço", "Jantar"]  # Padrão geral
            
            nutrition_data['refs'] = valid_refs
        
        return nutrition_data
    
    def add_food_to_library(self, food_data: Dict) -> Tuple[bool, str]:
        """
        Adiciona um alimento à biblioteca com validação de macros
        """
        try:
            # Valida os macros antes de adicionar
            validation_result = self.macro_validation_service.validate_macro_ranges(
                food_data['nome'], food_data
            )
            
            # Se há erros críticos, não adiciona
            if not validation_result['is_valid']:
                error_msg = f"Alimento {food_data['nome']} rejeitado por inconsistências nutricionais"
                self.log_message(error_msg, "ERROR")
                return False, error_msg
            
            # Se há warnings, registra mas permite adição
            if validation_result['warnings']:
                self.log_message(
                    f"Adicionando {food_data['nome']} com warnings: {validation_result['warnings']}", 
                    "WARNING"
                )
            
            # Extrai apenas o número da porção (remove "g", "ml", etc.)
            porcao_value = re.sub(r'[^\d.]', '', str(food_data['porcao']))
            if not porcao_value:
                porcao_value = "100"  # Valor padrão se não conseguir extrair
            
            # Garantir que refs seja sempre um array
            refs = food_data.get('refs', 'Adicionado automaticamente')
            if isinstance(refs, str):
                refs = [refs]
            elif not isinstance(refs, list):
                refs = ['Adicionado automaticamente']
            
            success, message = self.food_library.add_food(
                food_data['nome'],
                porcao_value,
                food_data['kcal'],
                food_data['prot'],
                food_data['carb'],
                food_data['fat'],
                refs
            )
            
            if success:
                self.log_message(f"Alimento adicionado à biblioteca: {food_data['nome']} (Score: {validation_result['score']:.1f}/10)")
            else:
                self.log_message(f"Falha ao adicionar alimento {food_data['nome']}: {message}", "ERROR")
            
            return success, message
            
        except Exception as e:
            error_msg = f"Erro ao adicionar alimento {food_data['nome']}: {str(e)}"
            self.log_message(error_msg, "ERROR")
            return False, error_msg
    
    def process_meal_plan_for_new_foods(self, meal_plan_text: str, auto_add: bool = False) -> Dict:
        """
        Processa um plano alimentar para identificar e opcionalmente adicionar novos alimentos
        """
        self.log_message("Iniciando processamento de plano alimentar para novos alimentos")
        
        result = {
            'success': True,
            'extracted_foods': [],
            'added_foods': [],
            'failed_foods': [],
            'summary': {}
        }
        
        try:
            # Extrai alimentos do plano
            extracted_foods = self.extract_foods_from_meal_plan(meal_plan_text)
            result['extracted_foods'] = extracted_foods
            
            if not extracted_foods:
                self.log_message("Nenhum alimento novo encontrado no plano alimentar")
                result['summary'] = {
                    'total_extracted': 0,
                    'total_added': 0,
                    'total_failed': 0
                }
                return result
            
            self.log_message(f"Encontrados {len(extracted_foods)} alimentos novos")
            
            if auto_add:
                # Obtém informações nutricionais e adiciona à biblioteca
                for food_info in extracted_foods:
                    food_name = food_info['name']
                    
                    # Obtém informações nutricionais
                    nutrition_data = self.get_food_nutrition_with_ai(food_name)
                    
                    if nutrition_data:
                        # Adiciona à biblioteca
                        success, message = self.add_food_to_library(nutrition_data)
                        
                        if success:
                            result['added_foods'].append({
                                'name': food_name,
                                'nutrition_data': nutrition_data,
                                'message': message
                            })
                        else:
                            result['failed_foods'].append({
                                'name': food_name,
                                'error': message
                            })
                    else:
                        result['failed_foods'].append({
                            'name': food_name,
                            'error': 'Não foi possível obter informações nutricionais'
                        })
            
            # Resumo
            result['summary'] = {
                'total_extracted': len(extracted_foods),
                'total_added': len(result['added_foods']),
                'total_failed': len(result['failed_foods'])
            }
            
            self.log_message(f"Processamento concluído: {result['summary']}")
            
        except Exception as e:
            error_msg = f"Erro no processamento: {str(e)}"
            self.log_message(error_msg, "ERROR")
            result['success'] = False
            result['error'] = error_msg
        
        return result
    
    def get_addition_statistics(self) -> Dict:
        """
        Retorna estatísticas sobre adições automáticas
        """
        try:
            # Lê o arquivo de log para obter estatísticas
            if not os.path.exists(self.log_file):
                return {
                    'total_additions': 0,
                    'last_addition': None,
                    'recent_additions': []
                }
            
            with open(self.log_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            additions = []
            for line in lines:
                if "Alimento adicionado à biblioteca:" in line:
                    # Extrai nome do alimento e timestamp
                    timestamp_match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', line)
                    food_match = re.search(r'Alimento adicionado à biblioteca: (.+)', line)
                    
                    if timestamp_match and food_match:
                        additions.append({
                            'timestamp': timestamp_match.group(1),
                            'food_name': food_match.group(1)
                        })
            
            return {
                'total_additions': len(additions),
                'last_addition': additions[-1] if additions else None,
                'recent_additions': additions[-10:] if additions else []  # Últimas 10 adições
            }
            
        except Exception as e:
            self.log_message(f"Erro ao obter estatísticas: {str(e)}", "ERROR")
            return {
                'total_additions': 0,
                'last_addition': None,
                'recent_additions': [],
                'error': str(e)
            }
