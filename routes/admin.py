"""
Rotas administrativas
"""
from flask import Blueprint, render_template
from auth import is_admin_authenticated

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/login')
def login_page():
    """Página de login para administradores"""
    return render_template('login.html')

@admin_bp.route('/admin-menu')
def admin_menu():
    """Menu principal do admin - apenas para admin autenticado"""
    if not is_admin_authenticated():
        return render_template('login.html')
    return render_template('admin_menu.html')

@admin_bp.route('/admin-substitutions')
def admin_substitutions():
    """Página de gerenciamento de substituições - apenas para admin autenticado"""
    if not is_admin_authenticated():
        return render_template('login.html')
    return render_template('admin_substitutions.html')

@admin_bp.route('/admin-settings')
def admin_settings():
    """Página de configurações do sistema - apenas para admin autenticado"""
    if not is_admin_authenticated():
        return render_template('login.html')
    return render_template('admin_settings.html')

@admin_bp.route('/admin-projects')
def admin_projects():
    """Página de gerenciamento de projetos - apenas para admin autenticado"""
    if not is_admin_authenticated():
        return render_template('login.html')
    return render_template('admin_projects.html')