"""
Sistema de Substituição de Alimentos - Nova Arquitetura
API Endpoints - Endpoints simplificados e padronizados
"""

from flask import Blueprint, request, jsonify
from datetime import datetime
import traceback

from services.substitution_manager import SubstitutionManager

# Cria blueprint para a API de substituição
substitution_bp = Blueprint('substitution_api', __name__, url_prefix='/api/substitution')

# Instância global do gerenciador de substituição
substitution_manager = None

def get_substitution_manager():
    """Obtém instância do gerenciador de substituição"""
    global substitution_manager
    if substitution_manager is None:
        substitution_manager = SubstitutionManager()
    return substitution_manager

@substitution_bp.route('/calculate', methods=['POST'])
def calculate_substitution():
    """
    Calcula equivalência entre dois alimentos.
    
    Body:
        {
            "original_food": "frango grelhado",
            "substitute_food": "tilápia",
            "quantity": 100,
            "unit": "g"
        }
    
    Returns:
        {
            "success": true,
            "data": {
                "original_food": "frango grelhado",
                "substitute_food": "tilápia",
                "original_quantity": 100,
                "substitute_quantity": 120,
                "ratio": 1.2,
                "compatibility_score": 0.95,
                "macros_difference": {...},
                "success": true,
                "message": "Substituição calculada com sucesso"
            }
        }
    """
    try:
        # Obtém dados da requisição
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "message": "Dados não fornecidos",
                "error": "MISSING_DATA"
            }), 400
        
        # Valida parâmetros obrigatórios
        required_fields = ["original_food", "substitute_food", "quantity"]
        for field in required_fields:
            if field not in data:
                return jsonify({
                    "success": False,
                    "message": f"Campo obrigatório não fornecido: {field}",
                    "error": "MISSING_FIELD"
                }), 400
        
        # Extrai parâmetros
        original_food = data["original_food"]
        substitute_food = data["substitute_food"]
        quantity = float(data["quantity"])
        unit = data.get("unit", "g")
        
        # Valida tipos
        if not isinstance(original_food, str) or not isinstance(substitute_food, str):
            return jsonify({
                "success": False,
                "message": "Nomes dos alimentos devem ser strings",
                "error": "INVALID_TYPE"
            }), 400
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            return jsonify({
                "success": False,
                "message": "Quantidade deve ser um número positivo",
                "error": "INVALID_QUANTITY"
            }), 400
        
        # Calcula substituição
        manager = get_substitution_manager()
        result = manager.calculate_substitution(original_food, substitute_food, quantity, unit)
        
        # Converte resultado para dicionário
        result_dict = {
            "original_food": result.original_food,
            "substitute_food": result.substitute_food,
            "original_quantity": result.original_quantity,
            "substitute_quantity": result.substitute_quantity,
            "ratio": result.ratio,
            "compatibility_score": result.compatibility_score,
            "macros_difference": result.macros_difference,
            "success": result.success,
            "message": result.message,
            "timestamp": result.timestamp.isoformat()
        }
        
        if result.success:
            return jsonify({
                "success": True,
                "data": result_dict,
                "message": "Substituição calculada com sucesso"
            }), 200
        else:
            return jsonify({
                "success": False,
                "data": result_dict,
                "message": result.message
            }), 400
            
    except ValueError as e:
        return jsonify({
            "success": False,
            "message": f"Erro de validação: {str(e)}",
            "error": "VALIDATION_ERROR"
        }), 400
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/similar', methods=['GET'])
def find_similar_foods():
    """
    Busca alimentos similares ao alimento especificado.
    
    Query Parameters:
        food_name: Nome do alimento
        limit: Número máximo de resultados (padrão: 10)
        tolerance: Tolerância para similaridade (padrão: 0.2)
    
    Returns:
        {
            "success": true,
            "data": {
                "food_name": "frango grelhado",
                "similar_foods": [...],
                "total_found": 5,
                "search_time": 0.123,
                "success": true,
                "message": "Encontrados 5 alimentos similares"
            }
        }
    """
    try:
        # Obtém parâmetros da query
        food_name = request.args.get('food_name')
        limit = int(request.args.get('limit', 10))
        tolerance = float(request.args.get('tolerance', 0.2))
        
        # Valida parâmetros
        if not food_name:
            return jsonify({
                "success": False,
                "message": "Parâmetro 'food_name' é obrigatório",
                "error": "MISSING_FOOD_NAME"
            }), 400
        
        if not isinstance(food_name, str):
            return jsonify({
                "success": False,
                "message": "Nome do alimento deve ser uma string",
                "error": "INVALID_FOOD_NAME"
            }), 400
        
        if limit < 1 or limit > 50:
            return jsonify({
                "success": False,
                "message": "Limite deve estar entre 1 e 50",
                "error": "INVALID_LIMIT"
            }), 400
        
        if tolerance < 0 or tolerance > 1:
            return jsonify({
                "success": False,
                "message": "Tolerância deve estar entre 0 e 1",
                "error": "INVALID_TOLERANCE"
            }), 400
        
        # Busca alimentos similares
        manager = get_substitution_manager()
        result = manager.find_similar_foods(food_name, limit, tolerance)
        
        # Converte resultado para dicionário
        result_dict = {
            "food_name": result.food_name,
            "similar_foods": result.similar_foods,
            "total_found": result.total_found,
            "search_time": result.search_time,
            "success": result.success,
            "message": result.message
        }
        
        if result.success:
            return jsonify({
                "success": True,
                "data": result_dict,
                "message": f"Encontrados {result.total_found} alimentos similares"
            }), 200
        else:
            return jsonify({
                "success": False,
                "data": result_dict,
                "message": result.message
            }), 400
            
    except ValueError as e:
        return jsonify({
            "success": False,
            "message": f"Erro de validação: {str(e)}",
            "error": "VALIDATION_ERROR"
        }), 400
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/validate', methods=['POST'])
def validate_substitution():
    """
    Valida uma substituição sem calcular a equivalência.
    
    Body:
        {
            "original_food": "frango grelhado",
            "substitute_food": "tilápia",
            "quantity": 100,
            "unit": "g"
        }
    
    Returns:
        {
            "success": true,
            "data": {
                "valid": true,
                "message": "Substituição válida",
                "suggestions": [...],
                "timestamp": "2025-09-28T21:22:00"
            }
        }
    """
    try:
        # Obtém dados da requisição
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "message": "Dados não fornecidos",
                "error": "MISSING_DATA"
            }), 400
        
        # Valida parâmetros obrigatórios
        required_fields = ["original_food", "substitute_food", "quantity"]
        for field in required_fields:
            if field not in data:
                return jsonify({
                    "success": False,
                    "message": f"Campo obrigatório não fornecido: {field}",
                    "error": "MISSING_FIELD"
                }), 400
        
        # Extrai parâmetros
        original_food = data["original_food"]
        substitute_food = data["substitute_food"]
        quantity = float(data["quantity"])
        unit = data.get("unit", "g")
        
        # Valida tipos
        if not isinstance(original_food, str) or not isinstance(substitute_food, str):
            return jsonify({
                "success": False,
                "message": "Nomes dos alimentos devem ser strings",
                "error": "INVALID_TYPE"
            }), 400
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            return jsonify({
                "success": False,
                "message": "Quantidade deve ser um número positivo",
                "error": "INVALID_QUANTITY"
            }), 400
        
        # Valida substituição
        manager = get_substitution_manager()
        result = manager.validate_substitution(original_food, substitute_food, quantity, unit)
        
        if result["valid"]:
            return jsonify({
                "success": True,
                "data": result,
                "message": "Substituição válida"
            }), 200
        else:
            return jsonify({
                "success": False,
                "data": result,
                "message": result["message"]
            }), 400
            
    except ValueError as e:
        return jsonify({
            "success": False,
            "message": f"Erro de validação: {str(e)}",
            "error": "VALIDATION_ERROR"
        }), 400
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/config', methods=['GET'])
def get_config():
    """
    Obtém configurações atuais do sistema.
    
    Returns:
        {
            "success": true,
            "data": {
                "tolerance": {...},
                "cache": {...},
                "logging": {...},
                "search": {...},
                "calculation": {...}
            }
        }
    """
    try:
        manager = get_substitution_manager()
        config = manager.get_substitution_config()
        
        return jsonify({
            "success": True,
            "data": config,
            "message": "Configurações obtidas com sucesso"
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/config', methods=['PUT'])
def update_config():
    """
    Atualiza configurações do sistema.
    
    Body:
        {
            "tolerance": {...},
            "cache": {...},
            "logging": {...},
            "search": {...},
            "calculation": {...}
        }
    
    Returns:
        {
            "success": true,
            "message": "Configurações atualizadas com sucesso"
        }
    """
    try:
        # Obtém dados da requisição
        data = request.get_json()
        
        if not data:
            return jsonify({
                "success": False,
                "message": "Dados não fornecidos",
                "error": "MISSING_DATA"
            }), 400
        
        # Atualiza configurações
        manager = get_substitution_manager()
        success = manager.update_substitution_config(data)
        
        if success:
            return jsonify({
                "success": True,
                "message": "Configurações atualizadas com sucesso"
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "Falha ao atualizar configurações",
                "error": "UPDATE_FAILED"
            }), 400
            
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/status', methods=['GET'])
def get_status():
    """
    Obtém status do sistema.
    
    Returns:
        {
            "success": true,
            "data": {
                "status": "operational",
                "components": {...},
                "cache_stats": {...},
                "config": {...},
                "timestamp": "2025-09-28T21:22:00"
            }
        }
    """
    try:
        manager = get_substitution_manager()
        status = manager.get_system_status()
        
        return jsonify({
            "success": True,
            "data": status,
            "message": "Status obtido com sucesso"
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/cache/stats', methods=['GET'])
def get_cache_stats():
    """
    Obtém estatísticas do cache.
    
    Returns:
        {
            "success": true,
            "data": {
                "enabled": true,
                "size": 150,
                "max_size": 1000,
                "hit_rate": 85.5,
                "hits": 1200,
                "misses": 200
            }
        }
    """
    try:
        manager = get_substitution_manager()
        stats = manager.get_cache_stats()
        
        return jsonify({
            "success": True,
            "data": stats,
            "message": "Estatísticas do cache obtidas com sucesso"
        }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.route('/cache/clear', methods=['POST'])
def clear_cache():
    """
    Limpa o cache do sistema.
    
    Returns:
        {
            "success": true,
            "message": "Cache limpo com sucesso"
        }
    """
    try:
        manager = get_substitution_manager()
        success = manager.clear_cache()
        
        if success:
            return jsonify({
                "success": True,
                "message": "Cache limpo com sucesso"
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "Falha ao limpar cache",
                "error": "CLEAR_FAILED"
            }), 400
            
    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Erro interno: {str(e)}",
            "error": "INTERNAL_ERROR",
            "traceback": traceback.format_exc()
        }), 500

@substitution_bp.errorhandler(404)
def not_found(error):
    """Handler para rotas não encontradas"""
    return jsonify({
        "success": False,
        "message": "Endpoint não encontrado",
        "error": "NOT_FOUND"
    }), 404

@substitution_bp.errorhandler(405)
def method_not_allowed(error):
    """Handler para métodos não permitidos"""
    return jsonify({
        "success": False,
        "message": "Método não permitido",
        "error": "METHOD_NOT_ALLOWED"
    }), 405

@substitution_bp.errorhandler(500)
def internal_error(error):
    """Handler para erros internos"""
    return jsonify({
        "success": False,
        "message": "Erro interno do servidor",
        "error": "INTERNAL_SERVER_ERROR"
    }), 500
