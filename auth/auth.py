"""
Funções de autenticação para administradores
"""
from flask import session
from config import Config

def is_admin_authenticated():
    """Verifica se o usuário está autenticado como admin"""
    return session.get('admin_authenticated', False)

def authenticate_admin(login, password):
    """Autentica o admin com login e senha"""
    if login == Config.ADMIN_CREDENTIALS['login'] and password == Config.ADMIN_CREDENTIALS['password']:
        session['admin_authenticated'] = True
        return True
    return False

def logout_admin():
    """Remove a autenticação do admin"""
    session.pop('admin_authenticated', None)
