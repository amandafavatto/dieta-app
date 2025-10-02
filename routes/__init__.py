"""
Módulo de rotas da aplicação Dieta
"""

from .main import main_bp
from .food_library import food_library_bp
from .admin import admin_bp
from .api import api_bp

__all__ = ['main_bp', 'food_library_bp', 'admin_bp', 'api_bp']
