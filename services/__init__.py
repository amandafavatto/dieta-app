"""
Módulo de serviços da aplicação Dieta
"""

from .meal_plan_service import MealPlanService
from .api_service import ApiService
from .food_substitution_service import FoodSubstitutionService

__all__ = ['MealPlanService', 'ApiService', 'FoodSubstitutionService']
