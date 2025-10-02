"""
Rotas principais da aplicação
"""
from flask import Blueprint, render_template, request, jsonify
import json

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/calc_macros')
def calc_macros():
    return render_template('calc_macros.html')

@main_bp.route('/user_diet_results')
def user_diet_results():
    """Página de resultados da dieta do usuário"""
    # Obtém os dados dos parâmetros da URL
    user_data_json = request.args.get('user_data', '{}')
    api_status = request.args.get('api_status', 'unknown')
    message = request.args.get('message', '')
    diet_markdown = request.args.get('diet_markdown', '')
    
    try:
        user_data = json.loads(user_data_json)
    except (json.JSONDecodeError, TypeError):
        user_data = {}
    
    return render_template('user_diet_results.html',
                         user_data=user_data,
                         api_status=api_status,
                         message=message,
                         diet_markdown=diet_markdown)

@main_bp.route('/blog')
def blog():
    return render_template('blog.html')

@main_bp.route('/workout')
def workout():
    return render_template('workout.html')

@main_bp.route('/test')
def test_page():
    """Página de teste para verificar se a API está funcionando"""
    return render_template('test_page.html')

@main_bp.route('/food-library-simple')
def food_library_simple():
    """Versão simplificada da biblioteca de alimentos para teste"""
    return render_template('food_library_simple.html')

@main_bp.route('/dashboard')
def dashboard():
    """Dashboard de estatísticas da biblioteca de alimentos"""
    return render_template('dashboard.html')