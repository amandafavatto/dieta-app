"""
Aplicação Dieta - Versão Modularizada
"""
from flask import Flask
from config import config
from routes import main_bp, food_library_bp, admin_bp, api_bp

def create_app(config_name='development'):
    """Factory function para criar a aplicação Flask"""
    app = Flask(__name__)
    
    # Configurações
    app.config.from_object(config[config_name])
    
    # Validação de configuração em produção
    if config_name == 'production':
        try:
            config[config_name].validate_production_config()
        except ValueError as e:
            app.logger.error(f"Erro de configuração: {e}")
            raise
    
    # Registra os blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(food_library_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)
    
    return app

# Cria a instância da aplicação
app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)