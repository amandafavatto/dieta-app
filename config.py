"""
Configurações da aplicação Dieta
"""
import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo config.env
load_dotenv('config.env')

class Config:
    """Configurações base da aplicação"""
    
    # Configurações do Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dieta_app_secret_key_2024_dev_only')
    JSON_AS_ASCII = False
    JSONIFY_PRETTYPRINT_REGULAR = True
    
    # Credenciais do admin (via variáveis de ambiente)
    ADMIN_CREDENTIALS = {
        'login': os.getenv('ADMIN_LOGIN', 'admin'),
        'password': os.getenv('ADMIN_PASSWORD', 'admin123')
    }
    
    # Arquivo para armazenar a biblioteca de alimentos
    FOOD_LIBRARY_FILE = 'food_library.json'
    
    # Configurações da API do Google AI
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Configurações do servidor
    HOST = '0.0.0.0'
    PORT = 5000
    DEBUG = True

class DevelopmentConfig(Config):
    """Configurações para desenvolvimento"""
    DEBUG = True

class ProductionConfig(Config):
    """Configurações para produção"""
    DEBUG = False
    SECRET_KEY = os.getenv('SECRET_KEY')
    
    # Validação obrigatória de variáveis de ambiente em produção
    @staticmethod
    def validate_production_config():
        """Valida se todas as variáveis obrigatórias estão definidas"""
        required_vars = ['GEMINI_API_KEY']  # Apenas API key é obrigatória
        missing_vars = []
        
        for var in required_vars:
            if not os.getenv(var) or os.getenv(var) == 'your_gemini_api_key_here':
                missing_vars.append(var)
        
        if missing_vars:
            raise ValueError(f"Variáveis de ambiente obrigatórias não definidas: {', '.join(missing_vars)}")
        
        return True

# Configuração padrão
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
