#!/usr/bin/env python3
"""
Script para gerar chave secreta segura para produção
"""
import secrets
import string

def generate_secret_key(length=32):
    """Gera uma chave secreta segura"""
    return secrets.token_hex(length)

def generate_admin_password(length=16):
    """Gera uma senha segura para admin"""
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(characters) for _ in range(length))

if __name__ == "__main__":
    print("=" * 50)
    print("GERADOR DE CONFIGURAÇÕES SEGURAS")
    print("=" * 50)
    print()
    
    print("1. SECRET_KEY para Flask:")
    print(f"   SECRET_KEY={generate_secret_key()}")
    print()
    
    print("2. Senha segura para admin:")
    print(f"   ADMIN_PASSWORD={generate_admin_password()}")
    print()
    
    print("3. Configurações para o Render:")
    print("   - Configure essas variáveis como Environment Variables")
    print("   - NUNCA commite essas chaves no código")
    print("   - Use credenciais diferentes para cada ambiente")
    print()
    print("=" * 50)
