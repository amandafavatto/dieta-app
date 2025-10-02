"""
Módulo de autenticação da aplicação Dieta
"""

from .auth import is_admin_authenticated, authenticate_admin, logout_admin

__all__ = ['is_admin_authenticated', 'authenticate_admin', 'logout_admin']
