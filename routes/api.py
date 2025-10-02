"""
Rotas da API
"""
from flask import Blueprint, request, jsonify, session
from models import FoodLibrary, MacroCalculator
from auth import is_admin_authenticated, authenticate_admin, logout_admin
from services import MealPlanService, ApiService
from services.meal_validation_service import MealValidationService
from services.food_substitution_service import FoodSubstitutionService
from services.auto_food_addition_service import AutoFoodAdditionService
import json
import os
import uuid
from datetime import datetime

api_bp = Blueprint('api', __name__)

# Instâncias dos serviços
food_library = FoodLibrary()
meal_plan_service = MealPlanService()
api_service = ApiService()
meal_validation_service = MealValidationService()
food_substitution_service = FoodSubstitutionService()
auto_food_addition_service = AutoFoodAdditionService()

def parse_meal_plan_to_structured_format(meal_plan_text, user_name, macros):
    """
    Converte o texto do plano alimentar em formato estruturado
    """
    import re
    
    try:
        meals = []
        lines = meal_plan_text.split('\n')
        current_meal = None
        current_foods = []

        for line in lines:
            trimmed_line = line.strip()
            
            # Detectar início de refeição - novo formato estruturado
            if re.match(r'^###\s*(.+)$', trimmed_line):
                # Salvar refeição anterior
                if current_meal and len(current_foods) > 0:
                    current_meal['foods'] = current_foods
                    calculate_meal_macros(current_meal)
                    meals.append(current_meal)
                
                # Iniciar nova refeição
                meal_name = re.match(r'^###\s*(.+)$', trimmed_line).group(1).strip()
                current_meal = {
                    'id': str(uuid.uuid4()),
                    'name': meal_name,
                    'calories': 0,
                    'protein': 0,
                    'carbs': 0,
                    'fat': 0,
                    'foods': []
                }
                current_foods = []
            # Detectar linha de macros da refeição - novo formato
            elif re.match(r'^kcal:\s*(\d+)\s*\|\s*proteina:\s*(\d+)g\s*\|\s*carbo:\s*(\d+)g\s*\|\s*gordura:\s*(\d+)g$', trimmed_line, re.IGNORECASE) and current_meal:
                macro_match = re.match(r'^kcal:\s*(\d+)\s*\|\s*proteina:\s*(\d+)g\s*\|\s*carbo:\s*(\d+)g\s*\|\s*gordura:\s*(\d+)g$', trimmed_line, re.IGNORECASE)
                if macro_match:
                    current_meal['calories'] = int(macro_match.group(1))
                    current_meal['protein'] = int(macro_match.group(2))
                    current_meal['carbs'] = int(macro_match.group(3))
                    current_meal['fat'] = int(macro_match.group(4))
            # Detectar alimentos - formato com ID opcional
            elif re.match(r'^•\s*(?:\[([^\]]+)\]\s*)?(.+?)\s*\(([^)]+)\)\s*-\s*kcal:\s*(\d+)\s*\|\s*proteina:\s*(\d+)g\s*\|\s*carbo:\s*(\d+)g\s*\|\s*gordura:\s*(\d+)g$', trimmed_line, re.IGNORECASE) and current_meal:
                food_match = re.match(r'^•\s*(?:\[([^\]]+)\]\s*)?(.+?)\s*\(([^)]+)\)\s*-\s*kcal:\s*(\d+)\s*\|\s*proteina:\s*(\d+)g\s*\|\s*carbo:\s*(\d+)g\s*\|\s*gordura:\s*(\d+)g$', trimmed_line, re.IGNORECASE)
                if food_match:
                    food_id = food_match.group(1)  # Pode ser None se não houver ID
                    food_name = food_match.group(2).strip()
                    quantity = food_match.group(3).strip()
                    calories = int(food_match.group(4))
                    protein = int(food_match.group(5))
                    carbs = int(food_match.group(6))
                    fat = int(food_match.group(7))
                    
                    current_foods.append({
                        'id': str(uuid.uuid4()),
                        'food_id': food_id,  # ID da biblioteca (se existir)
                        'name': food_name,
                        'quantity': quantity,
                        'calories': calories,
                        'protein': protein,
                        'carbs': carbs,
                        'fat': fat,
                        'from_library': food_id is not None  # Flag para identificar se veio da biblioteca
                    })
        
        # Salvar última refeição
        if current_meal and len(current_foods) > 0:
            current_meal['foods'] = current_foods
            calculate_meal_macros(current_meal)
            meals.append(current_meal)

        if len(meals) == 0:
            return None

        # Criar objeto da dieta
        diet = {
            'id': str(uuid.uuid4()),
            'user_name': user_name,
            'created_at': datetime.utcnow().isoformat() + 'Z',
            'meals': meals
        }

        calculate_total_macros(diet)
        return diet

    except Exception as e:
        print(f"Erro ao fazer parse da dieta: {e}")
        return None

def calculate_meal_macros(meal):
    """Calcula os macros de uma refeição"""
    meal['calories'] = sum(food['calories'] for food in meal['foods'])
    meal['protein'] = round(sum(food['protein'] for food in meal['foods']) * 10) / 10
    meal['carbs'] = round(sum(food['carbs'] for food in meal['foods']) * 10) / 10
    meal['fat'] = round(sum(food['fat'] for food in meal['foods']) * 10) / 10

def calculate_total_macros(diet):
    """Calcula os macros totais da dieta"""
    diet['total_calories'] = sum(meal['calories'] for meal in diet['meals'])
    diet['total_protein'] = round(sum(meal['protein'] for meal in diet['meals']) * 10) / 10
    diet['total_carbs'] = round(sum(meal['carbs'] for meal in diet['meals']) * 10) / 10
    diet['total_fat'] = round(sum(meal['fat'] for meal in diet['meals']) * 10) / 10

# ==========================
# Rotas da Biblioteca de Alimentos
# ==========================
@api_bp.route('/api/foods', methods=['GET'])
def get_foods():
    """Retorna todos os alimentos da biblioteca"""
    try:
        # Recarrega os alimentos do arquivo para garantir dados atualizados
        food_library.foods = food_library.load_foods()
        foods = food_library.get_foods()
        return jsonify({
            'success': True,
            'foods': foods
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/foods/by-id/<food_id>', methods=['GET'])
def get_food_by_id(food_id):
    """Retorna um alimento específico pelo ID"""
    try:
        food_name, food_data = food_library.get_food_by_id(food_id)
        if food_name and food_data:
            return jsonify({
                'success': True,
                'food_name': food_name,
                'food_data': food_data
            })
        else:
            return jsonify({
                'success': False,
                'error': f'Alimento com ID {food_id} não encontrado'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/foods/ids', methods=['GET'])
def get_all_food_ids():
    """Retorna todos os IDs dos alimentos"""
    try:
        ids = food_library.get_all_food_ids()
        return jsonify({
            'success': True,
            'ids': ids,
            'count': len(ids)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-library', methods=['GET'])
def get_food_library():
    """Retorna a biblioteca completa de alimentos"""
    try:
        # Recarrega os alimentos do arquivo para garantir dados atualizados
        food_library.foods = food_library.load_foods()
        foods = food_library.get_foods()
        return jsonify({
            'success': True,
            'foods': foods
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/foods/filter', methods=['POST'])
def filter_foods():
    """Filtra alimentos por nome e refeições"""
    try:
        data = request.json or {}
        name_filter = data.get('name', '').strip().lower()
        meal_filters = data.get('meals', [])
        
        all_foods = food_library.get_foods()
        filtered_foods = {}
        
        for food_name, food_data in all_foods.items():
            # Filtro por nome
            if name_filter and name_filter not in food_name.lower():
                continue
            
            # Filtro por refeições
            if meal_filters:
                food_meals = [meal.lower() for meal in food_data.get('Refs', [])]
                filter_meals = [meal.lower() for meal in meal_filters]
                
                # Verifica se pelo menos uma refeição do filtro está presente no alimento
                if not any(meal in food_meals for meal in filter_meals):
                    continue
            
            filtered_foods[food_name] = food_data
        
        return jsonify({
            'success': True,
            'foods': filtered_foods
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/foods', methods=['POST'])
def add_food():
    """Adiciona um novo alimento à biblioteca"""
    try:
        data = request.json or {}
        nome = data.get('nome', '').strip()
        porcao = data.get('porcao', 0)
        kcal = data.get('kcal', 0)
        prot = data.get('prot', 0)
        carb = data.get('carb', 0)
        fat = data.get('fat', 0)
        refs = data.get('refs', [])
        
        if not nome:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        success, message = food_library.add_food(nome, porcao, kcal, prot, carb, fat, refs)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'foods': food_library.get_foods()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/foods/<food_name>', methods=['DELETE'])
def delete_food(food_name):
    """Remove um alimento da biblioteca"""
    try:
        success, message = food_library.delete_food(food_name)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'foods': food_library.get_foods()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Autenticação Admin
# ==========================
@api_bp.route('/api/admin/login', methods=['POST'])
def admin_login():
    """Autentica o admin"""
    try:
        data = request.json or {}
        login = data.get('login', '').strip()
        password = data.get('password', '').strip()
        
        if authenticate_admin(login, password):
            return jsonify({
                'success': True,
                'message': 'Login realizado com sucesso'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Login ou senha incorretos'
            }), 401
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/admin/logout', methods=['POST'])
def admin_logout():
    """Remove a autenticação do admin"""
    try:
        logout_admin()
        return jsonify({
            'success': True,
            'message': 'Logout realizado com sucesso'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/admin/status', methods=['GET'])
def admin_status():
    """Verifica se o admin está autenticado"""
    try:
        return jsonify({
            'success': True,
            'authenticated': is_admin_authenticated()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Configuração do Sistema
# ==========================

CONFIG_FILE = 'system_config.json'

def load_system_config():
    """Carrega as configurações do sistema do arquivo JSON"""
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Configurações padrão se o arquivo não existir
            default_config = {
                "system": {
                    "debug_mode": False,
                    "system_language": "pt-BR",
                    "timezone": "America/Sao_Paulo",
                    "meal_plan_generator_status": "active"
                },
                "api": {
                    "gemini_api_key": "",
                    "api_timeout": 30,
                    "api_rate_limit": 60
                },
                "backup": {
                    "auto_backup": True,
                    "backup_time": "03:00",
                    "backup_retention": 30
                },
                "performance": {
                    "cache_duration": 60,
                    "max_results_page": 50
                },
                "notifications": {
                    "admin_email": "",
                    "notify_errors": True,
                    "notify_backup": False,
                    "notify_updates": False
                },
                "advanced": {
                    "detailed_logs": False,
                    "maintenance_mode": False
                },
                "last_updated": datetime.utcnow().isoformat() + 'Z'
            }
            save_system_config(default_config)
            return default_config
    except Exception as e:
        print(f"Erro ao carregar configurações: {e}")
        return {}

def save_system_config(config):
    """Salva as configurações do sistema no arquivo JSON"""
    try:
        config['last_updated'] = datetime.utcnow().isoformat() + 'Z'
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Erro ao salvar configurações: {e}")
        return False

@api_bp.route('/api/admin/settings', methods=['GET'])
def get_system_settings():
    """Retorna as configurações do sistema - apenas para admin autenticado"""
    try:
        if not is_admin_authenticated():
            return jsonify({
                'success': False,
                'error': 'Acesso negado. Admin não autenticado.'
            }), 401
            
        config = load_system_config()
        return jsonify({
            'success': True,
            'settings': config
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/admin/settings', methods=['POST'])
def save_system_settings():
    """Salva as configurações do sistema - apenas para admin autenticado"""
    try:
        if not is_admin_authenticated():
            return jsonify({
                'success': False,
                'error': 'Acesso negado. Admin não autenticado.'
            }), 401
            
        data = request.json or {}
        
        # Estrutura as configurações
        config = {
            "system": {
                "debug_mode": data.get('debug_mode', False),
                "system_language": data.get('system_language', 'pt-BR'),
                "timezone": data.get('timezone', 'America/Sao_Paulo'),
                "meal_plan_generator_status": data.get('meal_plan_generator_status', 'active')
            },
            "api": {
                "gemini_api_key": data.get('gemini_api_key', ''),
                "api_timeout": data.get('api_timeout', 30),
                "api_rate_limit": data.get('api_rate_limit', 60)
            },
            "backup": {
                "auto_backup": data.get('auto_backup', True),
                "backup_time": data.get('backup_time', '03:00'),
                "backup_retention": data.get('backup_retention', 30)
            },
            "performance": {
                "cache_duration": data.get('cache_duration', 60),
                "max_results_page": data.get('max_results_page', 50)
            },
            "notifications": {
                "admin_email": data.get('admin_email', ''),
                "notify_errors": data.get('notify_errors', True),
                "notify_backup": data.get('notify_backup', False),
                "notify_updates": data.get('notify_updates', False)
            },
            "advanced": {
                "detailed_logs": data.get('detailed_logs', False),
                "maintenance_mode": data.get('maintenance_mode', False)
            }
        }
        
        if save_system_config(config):
            return jsonify({
                'success': True,
                'message': 'Configurações salvas com sucesso!'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Erro ao salvar configurações'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/meal-plan-generator-status', methods=['GET'])
def get_meal_plan_generator_status():
    """Retorna apenas o status do gerador de planos alimentares (público)"""
    try:
        config = load_system_config()
        status = config.get('system', {}).get('meal_plan_generator_status', 'active')
        return jsonify({
            'success': True,
            'status': status
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Gerenciamento de Alimentos (Admin)
# ==========================
@api_bp.route('/api/admin/foods/<food_name>', methods=['PUT'])
def update_food_admin(food_name):
    """Atualiza um alimento (apenas para admin autenticado)"""
    try:
        if not is_admin_authenticated():
            return jsonify({
                'success': False,
                'error': 'Acesso negado. Faça login como admin.'
            }), 403
        
        data = request.json or {}
        nome_novo = data.get('nome', '').strip()
        porcao = data.get('porcao', 0)
        kcal = data.get('kcal', 0)
        prot = data.get('prot', 0)
        carb = data.get('carb', 0)
        fat = data.get('fat', 0)
        refs = data.get('refs', [])
        
        if not nome_novo:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        success, message = food_library.update_food(food_name, nome_novo, porcao, kcal, prot, carb, fat, refs)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'foods': food_library.get_foods()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/admin/foods/<food_name>', methods=['DELETE'])
def delete_food_admin(food_name):
    """Remove um alimento (apenas para admin autenticado)"""
    try:
        if not is_admin_authenticated():
            return jsonify({
                'success': False,
                'error': 'Acesso negado. Faça login como admin.'
            }), 403
        
        success, message = food_library.delete_food(food_name)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'foods': food_library.get_foods()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Cálculo de Macros
# ==========================
@api_bp.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json or {}
        nome = data.get('nome', '')
        sexo = data.get('sexo', 'feminino')
        idade = int(data.get('idade', 30))
        altura = float(data.get('altura', 170))
        peso = float(data.get('peso', 70))
        nivel_atividade = data.get('nivel_atividade', 'moderado')
        objetivo = data.get('objetivo', 'manutencao')
        objetivo_peso = data.get('objetivo_peso')
        cutting_agressivo = data.get('cutting_agressivo') == 'on'  # Checkbox retorna 'on' quando marcado
        cutting_fase = data.get('cutting_fase', 'fase1')  # Fase do cutting agressivo
        nivel_esforco = data.get('nivel_esforco', 'medio')
        horario_acordar = data.get('horario_acordar', '07:00')
        horario_treino = data.get('horario_treino', '18:00')
        horario_dormir = data.get('horario_dormir', '23:00')
        num_refeicoes = int(data.get('num_refeicoes', 6))
        
        # Validação do objetivo de peso para cutting
        if objetivo == 'cutting' and objetivo_peso:
            objetivo_peso = float(objetivo_peso)
            if objetivo_peso >= peso:
                return jsonify({'error': 'Para cutting, o objetivo de peso deve ser menor que o peso atual.'}), 400

        calc = MacroCalculator()
        
        # No modo 'Cutting agressivo', usar peso objetivo para cálculo de TMB/TDEE se disponível
        peso_para_tmb = peso
        if objetivo == 'cutting' and cutting_agressivo and objetivo_peso:
            peso_para_tmb = objetivo_peso
        
        tmb = calc.calculate_tmb(peso_para_tmb, altura, idade, sexo)
        tdee = calc.calculate_tdee(tmb, nivel_atividade)
        total_calories = calc.adjust_calories_for_goal(tdee, objetivo, nivel_atividade, cutting_agressivo, cutting_fase)
        
        # Para cutting (agressivo ou normal), usar as calorias ajustadas pelo déficit
        if objetivo == 'cutting':
            macros = calc.calculate_macros_for_calories(total_calories, peso, cutting_agressivo, cutting_fase)
        else:
            macros = calc.calculate_macros(peso, objetivo, nivel_esforco, cutting_agressivo)

        meals = calc.distribute_meals(macros, horario_acordar, horario_treino, horario_dormir, num_refeicoes)
        sleep_validation = calc.validate_sleep_time(horario_dormir, meals)
        
        # Cálculo do IMC e análise do objetivo de peso
        bmi_atual = calc.calculate_bmi(peso, altura)
        ideal_range = calc.get_ideal_weight_range(altura)
        weight_analysis = calc.analyze_weight_goal(peso, objetivo_peso, altura)


        # Controla se deve mostrar a distribuição de refeições
        show_meals_distribution = True
        
        result = {
            'nome': nome,
            'tmb': round(tmb),
            'tdee': round(tdee),
            'total_macros': macros,
            'meals': meals,
            'objetivo': objetivo.title(),
            'nivel_atividade': nivel_atividade.replace('_', ' ').title(),
            'sleep_validation': sleep_validation,
            'objetivo_peso': objetivo_peso,
            'cutting_agressivo': cutting_agressivo,
            'cutting_fase': cutting_fase,
            'show_meals_distribution': show_meals_distribution,
            'bmi_atual': round(bmi_atual, 1),
            'ideal_weight_range': ideal_range,
            'weight_analysis': weight_analysis,
        }
        resp = jsonify(result)
        resp.headers['Content-Type'] = 'application/json; charset=utf-8'
        resp.headers['Access-Control-Allow-Origin'] = '*'
        return resp

    except Exception as e:
        return jsonify({'error': str(e)}), 400

# ==========================
# Rotas de Validação de Planos Alimentares
# ==========================
@api_bp.route('/api/validate-meal-plan', methods=['POST'])
def validate_meal_plan():
    """Valida um plano alimentar gerado pela IA"""
    try:
        data = request.json or {}
        meal_plan_text = data.get('meal_plan', '')
        
        if not meal_plan_text:
            return jsonify({
                'success': False,
                'error': 'Plano alimentar não fornecido'
            }), 400
        
        # Valida o plano alimentar
        validation_result = meal_validation_service.validate_meal_plan(meal_plan_text)
        
        return jsonify({
            'success': True,
            'validation': validation_result,
            'validation_report': meal_validation_service.generate_validation_report(validation_result)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

# ==========================
# Rotas de Geração de Planos Alimentares
# ==========================
@api_bp.route('/api/generate-meal-plan', methods=['POST'])
def generate_meal_plan():
    """Gera um plano alimentar personalizado usando Google AI API"""
    try:
        data = request.json or {}
        
        # Extrai os dados necessários
        nome = data.get('nome', 'Usuário')
        objetivo = data.get('objetivo', 'manutenção')
        nivel_atividade = data.get('nivel_atividade', 'moderado')
        macros = data.get('macros', {})
        peso = data.get('peso', 70)
        altura = data.get('altura', 170)
        idade = data.get('idade', 30)
        sexo = data.get('sexo', 'feminino')
        cutting_agressivo = data.get('cutting_agressivo', False)
        cutting_fase = data.get('cutting_fase', 'fase1')
        num_refeicoes = data.get('num_refeicoes', 6)
        
        # Restrições e preferências alimentares
        restricoes = data.get('restricoes_alimentares', [])
        preferencias = data.get('preferencias', [])
        alimentos_evitar = data.get('alimentos_evitar', [])
        
        # Validação básica
        if not macros or not macros.get('calories'):
            return jsonify({
                'success': False,
                'error': 'Dados de macros não encontrados'
            }), 400
        
        # Calcula a distribuição de macros por refeição
        refeicoes, meal_distribution = meal_plan_service.calculate_macro_distribution(macros, num_refeicoes, objetivo, cutting_agressivo)
        
        # Prepara o contexto detalhado para a IA
        meal_distribution_text = ""
        for refeicao in refeicoes:
            dist = meal_distribution[refeicao]
            meal_distribution_text += f"""
{refeicao}:
- Calorias: {dist['calories']} kcal
- Proteína: {dist['protein']}g
- Carboidrato: {dist['carbs']}g
- Gordura: {dist['fat']}g
"""
        
        # Prepara a biblioteca de alimentos para o prompt
        food_library_context = ""
        foods = food_library.get_foods()
        for food_name, food_data in foods.items():
            food_id = food_data.get('id', 'N/A')
            porcao = food_data.get('porcao', 0)
            kcal = food_data.get('kcal', 0)
            carb = food_data.get('carb', 0)
            prot = food_data.get('prot', 0)
            fat = food_data.get('fat', 0)
            refs = ', '.join(food_data.get('Refs', []))
            food_library_context += f"- [{food_id}] {food_name.title()} - {porcao} | {kcal} | {carb} | {prot} | {fat} | {refs}\n"
        
        # Restrições e preferências
        restrictions_context = ""
        if restricoes or preferencias or alimentos_evitar:
            restrictions_context = f"""
RESTRIÇÕES E PREFERÊNCIAS:
- Restrições alimentares: {', '.join(restricoes) if restricoes else 'Nenhuma'}
- Preferências: {', '.join(preferencias) if preferencias else 'Nenhuma especificada'}
- Evitar: {', '.join(alimentos_evitar) if alimentos_evitar else 'Nenhum alimento especificado'}
"""
        
        # System instruction para orientar a IA
        system_instruction = """
Você é um nutricionista experiente especializado em planos alimentares personalizados baseados em evidências científicas.

DIRETRIZES NUTRICIONAIS FUNDAMENTAIS:

1. TIMING NUTRICIONAL:
   - Pré-treino: Carboidratos de absorção rápida (banana, goiabada, pão integral, doce de leite)
   - Pós-treino: Proteína + carboidratos para recuperação muscular
   - Antes de dormir: Proteína de digestão lenta (caseína, cottage)

2. QUALIDADE DOS ALIMENTOS:
   - Priorize alimentos minimamente processados.
   - Use versões desnatadas/light quando apropriado ({objetivo}).
   - Inclua variedade de cores em frutas e vegetais - **NÃO contabilize kcal ou macros desses itens (tratados como "à vontade")**.

3. ESTRATÉGIAS ESPECÍFICAS POR OBJETIVO:
   {'- CUTTING: Alimentos de baixa densidade calórica, mais vegetais, proteínas magras' if 'cutting' in objetivo.lower() else ''}
   {'- BULKING: Alimentos densos em calorias, gorduras saudáveis, porções maiores' if 'bulking' in objetivo.lower() else ''}
   {'- MANUTENÇÃO: Equilíbrio entre saciedade e praticidade' if 'manutencao' in objetivo.lower() else ''}

4. PRATICIDADE E SUSTENTABILIDADE:
   - Alimentos acessíveis e de fácil preparo.
   - Considere rotina e estilo de vida.
   - Considere suplementação com whey quando necessário para bater proteína (Café da manhã e lanches).

REGRAS TÉCNICAS E DE SAÍDA OBRIGATÓRIAS:

A. CLAREZA E PRECISÃO MATEMÁTICA:
   - Todos os valores (kcal, proteína, carbo, gordura) devem ser **números inteiros exatos**.
   - As somas de macros devem ser matematicamente precisas.
   - Use EXATAMENTE os valores de distribuição fornecidos para cada refeição e no total do dia.
   - **CRÍTICO:** As calorias dos alimentos que compõem uma refeição DEVEM somar **EXATAMENTE** as calorias totais dessa refeição.
   - A soma total de todas as refeições não pode ultrapassar 50 kcal do total diário, mas o ideal é a **precisão máxima ($\pm 1$ kcal)**.

B. FORMATAÇÃO E CONTEÚDO:
   - **PROIBIÇÃO DE CONTEÚDO INTERMEDIÁRIO:** **NUNCA** inclua linhas de "AJUSTE MATEMÁTICO", "RASSEIO", ou **qualquer outra nota de cálculo ou descarte** no *output* final. O plano deve ser limpo e validado.
   - Priorize alimentos da biblioteca (use IDs). Para alimentos não catalogados, use o formato **[INCLUIR]**.
   - A saída deve conter **APENAS** o plano alimentar formatado, sem introdução, conclusão ou explicações de processo.
        """
        
        # Prompt com contexto completo
        prompt = f"""
Crie um plano alimentar para {nome} seguindo EXATAMENTE o formato especificado abaixo.

**REGRAS TÉCNICAS OBRIGATÓRIAS:**

1. PROIBIÇÃO DE CONTEÚDO BRUTO: **NUNCA** inclua linhas de "AJUSTE MATEMÁTICO", "RASSEIO", ou "NOTA" no plano alimentar final. Apenas o resultado validado e limpo é aceito.
2. Todos os valores de macros e kcal devem ser números **inteiros exatos**.
3. A soma das calorias (kcal) dos alimentos de uma refeição **DEVE ser exatamente igual** às calorias totais daquela refeição.
4. A soma total de todas as refeições não pode ter uma diferença maior que $\pm 1$ kcal do total diário, para garantir a precisão no arredondamento.
5. Use EXATAMENTE os valores de distribuição fornecidos para cada refeição e no total do dia.
6. Priorize alimentos da biblioteca (use IDs). Para alimentos não catalogados, use o formato **[INCLUIR]**.
7. RESPEITE todas as restrições alimentares, preferências e alimentos a evitar especificados acima

MACROS DIÁRIOS TOTAIS:
- Calorias: {macros.get('calories', 0)} kcal
- Proteína: {macros.get('protein', 0)}g
- Carboidrato: {macros.get('carbs', 0)}g
- Gordura: {macros.get('fat', 0)}g

DISTRIBUIÇÃO POR REFEIÇÃO (USE EXATAMENTE ESTES VALORES E GARANTA QUE A SOMA DAS CALORIAS DOS ALIMENTOS SEJA EXATAMENTE IGUAL AS CALORIAS DA REFEIÇÃO):
{meal_distribution_text}

DE PREFERENCIA E RESTRIÇÕES ALIMENTARES:
{restrictions_context}

BIBLIOTECA DE ALIMENTOS DISPONÍVEIS (PRIORIZE ESTES):
{food_library_context}

FORMATO OBRIGATÓRIO DA RESPOSTA:
(O formato deve ser APENAS o plano alimentar final, sem nenhuma linha de explicação extra ou de cálculo.)

### NOME DA REFEIÇÃO
kcal: [valor] | proteina: [valor]g | carbo: [valor]g | gordura: [valor]g

• [ID] [Nome do alimento] ([quantidade em gramas/ml]) - kcal: [valor] | proteina: [valor]g | carbo: [valor]g | gordura: [valor]g
• [ID] [Nome do alimento] ([quantidade em gramas/ml]) - kcal: [valor] | proteina: [valor]g | carbo: [valor]g | gordura: [valor]g

EXEMPLO DE FORMATO:
### CAFÉ DA MANHÃ
kcal: 400 | proteina: 25g | carbo: 45g | gordura: 12g

• [00008] Aveia (50g) - kcal: 200 | proteina: 7g | carbo: 35g | gordura: 4g
• [00010] Banana (1 unidade) - kcal: 100 | proteina: 1g | carbo: 25g | gordura: 0g
• [INCLUIR] Leite desnatado (200ml) - kcal: 100 | proteina: 17g | carbo: 10g | gordura: 8g"""

        # Tenta usar a API do Google AI
        if api_service.is_api_available():
            meal_plan, error = api_service.generate_meal_plan_with_ai(prompt, system_instruction)
            
            if meal_plan:
                # Valida o plano alimentar gerado
                validation_result = meal_validation_service.validate_meal_plan(meal_plan)
                
                # Processa o plano alimentar para identificar e adicionar novos alimentos automaticamente
                auto_addition_result = auto_food_addition_service.process_meal_plan_for_new_foods(meal_plan, auto_add=True)
                
                # Parse do plano alimentar para formato estruturado
                structured_diet = parse_meal_plan_to_structured_format(meal_plan, nome, macros)
                
                return jsonify({
                    'success': True,
                    'meal_plan': meal_plan,
                    'structured_diet': structured_diet,
                    'api_status': 'success',
                    'validation': validation_result,
                    'validation_report': meal_validation_service.generate_validation_report(validation_result),
                    'auto_addition': auto_addition_result
                })
            else:
                # API falhou - retorna status de manutenção
                return jsonify({
                    'success': False,
                    'api_status': 'maintenance',
                    'message': 'Sistema em manutencao. Nossa API de geracao de dietas esta temporariamente indisponivel.',
                    'original_error': error
                })
        else:
            # Se não houver API key configurada, retorna status de manutenção
            return jsonify({
                'success': False,
                'api_status': 'no_key',
                'message': 'Sistema em manutencao. Nossa API de geracao de dietas esta temporariamente indisponivel.',
            })
            
    except Exception as e:
        print(f"Erro interno: {str(e)} - sistema em manutenção")
        
        return jsonify({
            'success': False,
            'api_status': 'maintenance',
            'message': 'Sistema em manutencao. Nossa API de geracao de dietas esta temporariamente indisponivel.',
            'original_error': str(e)
        })

# ==========================
# Rotas de Substituição de Alimentos
# ==========================
@api_bp.route('/api/food-substitutions/<food_name>', methods=['GET'])
def get_food_substitutions(food_name):
    """Retorna todas as substituições para um alimento específico"""
    try:
        substitutions = food_substitution_service.get_substitutions(food_name)
        return jsonify({
            'success': True,
            'food_name': food_name,
            'substitutions': substitutions
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-substitutions/all', methods=['GET'])
def get_all_substitutions():
    """Retorna todas as substituições configuradas"""
    try:
        substitutions = food_substitution_service.get_all_substitutions()
        return jsonify({
            'success': True,
            'substitutions': substitutions
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-substitutions/calculate', methods=['POST'])
def calculate_substitution():
    """Calcula a quantidade equivalente de um alimento substituto"""
    try:
        data = request.json or {}
        original_food = data.get('original_food', '').strip()
        original_quantity = data.get('original_quantity', 0)
        substitute_food = data.get('substitute_food', '').strip()
        
        if not original_food or not substitute_food:
            return jsonify({
                'success': False,
                'error': 'Alimento original e substituto são obrigatórios'
            }), 400
        
        try:
            original_quantity = float(original_quantity)
            if original_quantity <= 0:
                return jsonify({
                    'success': False,
                    'error': 'Quantidade deve ser um número positivo'
                }), 400
        except ValueError:
            return jsonify({
                'success': False,
                'error': 'Quantidade deve ser um número válido'
            }), 400
        
        result, error = food_substitution_service.calculate_substitution(
            original_food, original_quantity, substitute_food
        )
        
        if result:
            return jsonify({
                'success': True,
                'substitution': result
            })
        else:
            return jsonify({
                'success': False,
                'error': error
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-substitutions/similar', methods=['POST'])
def find_similar_foods():
    """Encontra alimentos com macros similares para sugerir substituições"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '').strip()
        tolerance_percent = data.get('tolerance_percent', 20)
        
        if not food_name:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        try:
            tolerance_percent = float(tolerance_percent)
            if tolerance_percent < 0 or tolerance_percent > 100:
                return jsonify({
                    'success': False,
                    'error': 'Tolerância deve estar entre 0 e 100'
                }), 400
        except ValueError:
            return jsonify({
                'success': False,
                'error': 'Tolerância deve ser um número válido'
            }), 400
        
        similar_foods, error = food_substitution_service.find_similar_foods(food_name, tolerance_percent)
        
        if error:
            return jsonify({
                'success': False,
                'error': error
            }), 400
        
        return jsonify({
            'success': True,
            'food_name': food_name,
            'tolerance_percent': tolerance_percent,
            'similar_foods': similar_foods
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-substitutions/meal-category', methods=['POST'])
def get_meal_category_substitutions():
    """Retorna substituições de alimentos da mesma categoria de refeição"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '').strip()
        meal_name = data.get('meal_name', '').strip()
        max_suggestions = data.get('max_suggestions', 5)
        
        if not food_name:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        if not meal_name:
            return jsonify({
                'success': False,
                'error': 'Nome da refeição é obrigatório'
            }), 400
        
        substitutions = food_substitution_service.get_meal_category_substitutions(
            food_name, meal_name, max_suggestions
        )
        
        return jsonify({
            'success': True,
            'food_name': food_name,
            'meal_name': meal_name,
            'substitutions': substitutions
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-substitutions/calculate-equivalent', methods=['POST'])
def calculate_equivalent_quantity():
    """Calcula quantidade equivalente baseada em macros"""
    try:
        data = request.json or {}
        original_food = data.get('original_food', '').strip()
        original_quantity = data.get('original_quantity', 0)
        substitute_food = data.get('substitute_food', '').strip()
        target_macros = data.get('target_macros', None)
        
        if not original_food or not substitute_food:
            return jsonify({
                'success': False,
                'error': 'Alimento original e substituto são obrigatórios'
            }), 400
        
        try:
            original_quantity = float(original_quantity)
            if original_quantity <= 0:
                return jsonify({
                    'success': False,
                    'error': 'Quantidade deve ser um número positivo'
                }), 400
        except ValueError:
            return jsonify({
                'success': False,
                'error': 'Quantidade deve ser um número válido'
            }), 400
        
        # Usar nova lógica de substituição baseada em macros por grama
        result, error = food_substitution_service.calculate_substitution_with_new_logic(
            original_food, substitute_food, original_quantity
        )
        
        if result:
            return jsonify({
                'success': True,
                'calculation': result
            })
        else:
            return jsonify({
                'success': False,
                'error': error
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/food-substitutions/get', methods=['POST'])
def get_substitutions():
    """Retorna as substituições configuradas para um alimento"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '').strip()
        
        if not food_name:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        substitutions = food_substitution_service.get_substitutions(food_name)
        
        return jsonify({
            'success': True,
            'food_name': food_name,
            'substitutions': substitutions
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Gerenciamento de Substituições (Admin)
# ==========================
@api_bp.route('/api/admin/food-substitutions', methods=['POST'])
def add_substitution_admin():
    """Adiciona uma nova substituição (apenas para admin autenticado)"""
    try:
        if not is_admin_authenticated():
            return jsonify({
                'success': False,
                'error': 'Acesso negado. Faça login como admin.'
            }), 403
        
        data = request.json or {}
        original_food = data.get('original_food', '').strip()
        substitute_food = data.get('substitute_food', '').strip()
        ratio = data.get('ratio', 0)
        description = data.get('description', '').strip()
        
        if not original_food or not substitute_food:
            return jsonify({
                'success': False,
                'error': 'Alimento original e substituto são obrigatórios'
            }), 400
        
        try:
            ratio = float(ratio)
            if ratio <= 0:
                return jsonify({
                    'success': False,
                    'error': 'Ratio deve ser um número positivo'
                }), 400
        except ValueError:
            return jsonify({
                'success': False,
                'error': 'Ratio deve ser um número válido'
            }), 400
        
        success, message = food_substitution_service.add_substitution(
            original_food, substitute_food, ratio, description
        )
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'substitutions': food_substitution_service.get_all_substitutions()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/admin/food-substitutions', methods=['DELETE'])
def remove_substitution_admin():
    """Remove uma substituição (apenas para admin autenticado)"""
    try:
        if not is_admin_authenticated():
            return jsonify({
                'success': False,
                'error': 'Acesso negado. Faça login como admin.'
            }), 403
        
        data = request.json or {}
        original_food = data.get('original_food', '').strip()
        substitute_food = data.get('substitute_food', '').strip()
        
        if not original_food or not substitute_food:
            return jsonify({
                'success': False,
                'error': 'Alimento original e substituto são obrigatórios'
            }), 400
        
        success, message = food_substitution_service.remove_substitution(original_food, substitute_food)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'substitutions': food_substitution_service.get_all_substitutions()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Adi��o Autom�tica de Alimentos
# ==========================
# ==========================
# Rotas de Adição Automática de Alimentos
# ==========================

@api_bp.route('/api/process-meal-plan-for-new-foods', methods=['POST'])
def process_meal_plan_for_new_foods():
    """Processa um plano alimentar para identificar novos alimentos"""
    try:
        data = request.json or {}
        meal_plan_text = data.get('meal_plan', '')
        auto_add = data.get('auto_add', False)
        
        if not meal_plan_text:
            return jsonify({
                'success': False,
                'error': 'Plano alimentar não fornecido'
            }), 400
        
        # Processa o plano alimentar
        result = auto_food_addition_service.process_meal_plan_for_new_foods(meal_plan_text, auto_add)
        
        return jsonify({
            'success': True,
            'result': result
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/get-food-nutrition', methods=['POST'])
def get_food_nutrition():
    """Obtém informações nutricionais de um alimento usando IA"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '')
        
        if not food_name:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        # Obtém informações nutricionais
        nutrition_data = auto_food_addition_service.get_food_nutrition_with_ai(food_name)
        
        if nutrition_data:
            return jsonify({
                'success': True,
                'nutrition_data': nutrition_data
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Não foi possível obter informações nutricionais'
            }), 400
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/add-food-automatically', methods=['POST'])
def add_food_automatically():
    """Adiciona um alimento à biblioteca automaticamente"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '')
        
        if not food_name:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        # Obtém informações nutricionais
        nutrition_data = auto_food_addition_service.get_food_nutrition_with_ai(food_name)
        
        if not nutrition_data:
            return jsonify({
                'success': False,
                'error': 'Não foi possível obter informações nutricionais'
            }), 400
        
        # Adiciona à biblioteca
        success, message = auto_food_addition_service.add_food_to_library(nutrition_data)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'nutrition_data': nutrition_data,
                'foods': food_library.get_foods()
            })
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/auto-addition-statistics', methods=['GET'])
def get_auto_addition_statistics():
    """Retorna estatísticas sobre adições automáticas"""
    try:
        statistics = auto_food_addition_service.get_addition_statistics()
        
        return jsonify({
            'success': True,
            'statistics': statistics
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# ==========================
# Rotas de Valida��o de Macros
# ==========================
@api_bp.route('/api/validate-food-macros', methods=['POST'])
def validate_food_macros():
    """Valida macros de um alimento"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '')
        nutrition_data = data.get('nutrition_data', {})
        
        if not food_name or not nutrition_data:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento e dados nutricionais são obrigatórios'
            }), 400
        
        # Valida os macros
        validation_result = auto_food_addition_service.macro_validation_service.validate_macro_ranges(
            food_name, nutrition_data
        )
        
        return jsonify({
            'success': True,
            'validation': validation_result,
            'report': auto_food_addition_service.macro_validation_service.get_validation_report(validation_result)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/validate-multiple-foods', methods=['POST'])
def validate_multiple_foods():
    """Valida macros de múltiplos alimentos"""
    try:
        data = request.json or {}
        foods_data = data.get('foods_data', [])
        
        if not foods_data:
            return jsonify({
                'success': False,
                'error': 'Lista de alimentos é obrigatória'
            }), 400
        
        # Valida múltiplos alimentos
        validation_results = auto_food_addition_service.macro_validation_service.validate_multiple_foods(foods_data)
        
        return jsonify({
            'success': True,
            'results': validation_results
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api_bp.route('/api/classify-food-type', methods=['POST'])
def classify_food_type():
    """Classifica o tipo de um alimento"""
    try:
        data = request.json or {}
        food_name = data.get('food_name', '')
        
        if not food_name:
            return jsonify({
                'success': False,
                'error': 'Nome do alimento é obrigatório'
            }), 400
        
        # Classifica o tipo do alimento
        food_type = auto_food_addition_service.macro_validation_service.classify_food_type(food_name)
        
        return jsonify({
            'success': True,
            'food_name': food_name,
            'food_type': food_type
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

# =============================================================================
# ROTAS PARA GERENCIAMENTO DE PROJETOS
# =============================================================================

@api_bp.route('/api/admin/projects', methods=['GET'])
def get_projects():
    """Obter todos os projetos"""
    try:
        if not is_admin_authenticated():
            return jsonify({'success': False, 'error': 'Acesso negado'}), 401
        
        projects_file = 'projects.json'
        
        if not os.path.exists(projects_file):
            return jsonify({'success': True, 'projects': []})
        
        with open(projects_file, 'r', encoding='utf-8') as f:
            projects = json.load(f)
        
        return jsonify({'success': True, 'projects': projects})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@api_bp.route('/api/admin/projects', methods=['POST'])
def create_project():
    """Criar novo projeto"""
    try:
        if not is_admin_authenticated():
            return jsonify({'success': False, 'error': 'Acesso negado'}), 401
        
        data = request.get_json()
        
        # Validar dados obrigatórios
        required_fields = ['name', 'description', 'priority', 'phase']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'success': False, 'error': f'Campo {field} é obrigatório'}), 400
        
        projects_file = 'projects.json'
        projects = []
        
        if os.path.exists(projects_file):
            with open(projects_file, 'r', encoding='utf-8') as f:
                projects = json.load(f)
        
        # Criar novo projeto
        new_project = {
            'id': len(projects) + 1,
            'name': data['name'],
            'description': data['description'],
            'priority': data['priority'],
            'phase': data['phase'],
            'documentation': data.get('documentation', ''),
            'notes': data.get('notes', ''),
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        
        projects.append(new_project)
        
        # Salvar no arquivo
        with open(projects_file, 'w', encoding='utf-8') as f:
            json.dump(projects, f, ensure_ascii=False, indent=2)
        
        return jsonify({'success': True, 'project': new_project})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@api_bp.route('/api/admin/projects/<int:project_id>', methods=['PUT'])
def update_project(project_id):
    """Atualizar projeto existente"""
    try:
        if not is_admin_authenticated():
            return jsonify({'success': False, 'error': 'Acesso negado'}), 401
        
        data = request.get_json()
        
        projects_file = 'projects.json'
        
        if not os.path.exists(projects_file):
            return jsonify({'success': False, 'error': 'Projeto não encontrado'}), 404
        
        with open(projects_file, 'r', encoding='utf-8') as f:
            projects = json.load(f)
        
        # Encontrar projeto
        project_index = None
        for i, project in enumerate(projects):
            if project['id'] == project_id:
                project_index = i
                break
        
        if project_index is None:
            return jsonify({'success': False, 'error': 'Projeto não encontrado'}), 404
        
        # Atualizar projeto
        projects[project_index].update({
            'name': data.get('name', projects[project_index]['name']),
            'description': data.get('description', projects[project_index]['description']),
            'priority': data.get('priority', projects[project_index]['priority']),
            'phase': data.get('phase', projects[project_index]['phase']),
            'documentation': data.get('documentation', projects[project_index].get('documentation', '')),
            'notes': data.get('notes', projects[project_index].get('notes', '')),
            'updated_at': datetime.now().isoformat()
        })
        
        # Salvar no arquivo
        with open(projects_file, 'w', encoding='utf-8') as f:
            json.dump(projects, f, ensure_ascii=False, indent=2)
        
        return jsonify({'success': True, 'project': projects[project_index]})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@api_bp.route('/api/admin/projects/<int:project_id>', methods=['DELETE'])
def delete_project(project_id):
    """Excluir projeto"""
    try:
        if not is_admin_authenticated():
            return jsonify({'success': False, 'error': 'Acesso negado'}), 401
        
        projects_file = 'projects.json'
        
        if not os.path.exists(projects_file):
            return jsonify({'success': False, 'error': 'Projeto não encontrado'}), 404
        
        with open(projects_file, 'r', encoding='utf-8') as f:
            projects = json.load(f)
        
        # Encontrar e remover projeto
        project_index = None
        for i, project in enumerate(projects):
            if project['id'] == project_id:
                project_index = i
                break
        
        if project_index is None:
            return jsonify({'success': False, 'error': 'Projeto não encontrado'}), 404
        
        deleted_project = projects.pop(project_index)
        
        # Salvar no arquivo
        with open(projects_file, 'w', encoding='utf-8') as f:
            json.dump(projects, f, ensure_ascii=False, indent=2)
        
        return jsonify({'success': True, 'message': 'Projeto excluído com sucesso'})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500