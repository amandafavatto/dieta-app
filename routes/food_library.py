"""
Rotas da biblioteca de alimentos
"""
from flask import Blueprint, render_template

food_library_bp = Blueprint('food_library', __name__)

@food_library_bp.route('/food-library')
def food_library_page():
    return render_template('food_library.html')
