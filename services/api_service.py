"""
Serviço para integração com APIs externas
"""
import os
import json
from datetime import datetime
from google import genai
from config import Config

class ApiService:
    """Serviço responsável pela integração com APIs externas"""
    
    def __init__(self):
        # Carrega a API key da configuração
        self.api_key = Config.GEMINI_API_KEY
        self.log_file = "logs/gemini_raw_response.log"
        
        # Cria o diretório de logs se não existir
        os.makedirs("logs", exist_ok=True)
    
    def log_raw_response(self, prompt, system_instruction, response_text, error=None):
        """Registra a resposta bruta da Gemini no log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        log_entry = f"""
{'='*80}
[{timestamp}] RESPOSTA BRUTA DA GEMINI API
{'='*80}

PROMPT ENVIADO:
{'-'*40}
{system_instruction}

{prompt}
{'-'*40}

RESPOSTA RECEBIDA:
{'-'*40}
{response_text if response_text else 'RESPOSTA VAZIA'}
{'-'*40}

ERRO (se houver):
{'-'*40}
{error if error else 'Nenhum erro'}
{'-'*40}

{'='*80}

"""
        
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_entry)
        except Exception as e:
            print(f"Erro ao escrever log da Gemini: {e}")

    def generate_meal_plan_with_ai(self, prompt, system_instruction):
        """Gera plano alimentar usando a API do Google AI"""
        if not self.api_key:
            return None, "API key não configurada"
        
        try:
            # Configura a API key na variável de ambiente
            os.environ['GEMINI_API_KEY'] = self.api_key
            
            # Cria o cliente (exatamente igual ao teste que funcionou)
            client = genai.Client()
            
            # Usa apenas o modelo que sabemos que funciona
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"{system_instruction}\n\n{prompt}",
                config={
                    "temperature": 0.7,
                    "maxOutputTokens": 2048,
                    "thinkingConfig": {
                        "thinkingBudget": 0  # Desabilita thinking para velocidade
                    }
                }
            )
            
            # LOG DA RESPOSTA BRUTA - SEM TRATAMENTO
            response_text = response.text if hasattr(response, 'text') else None
            
            # Registra a resposta bruta no log
            self.log_raw_response(prompt, system_instruction, response_text, None)
            
            # Verifica se há texto válido
            if response_text and response_text.strip():
                return response_text, None
            else:
                self.log_raw_response(prompt, system_instruction, None, "Resposta vazia da API")
                return None, "Resposta vazia da API"
            
        except Exception as e:
            error_msg = str(e)
            # Registra o erro no log também
            self.log_raw_response(prompt, system_instruction, None, error_msg)
            
            if "quota" in error_msg.lower() or "billing" in error_msg.lower():
                return None, "Quota da API excedida. Verifique sua conta Google AI Studio."
            else:
                return None, f"Erro na API: {error_msg}"
    
    def is_api_available(self):
        """Verifica se a API está disponível"""
        return self.api_key is not None and len(self.api_key.strip()) > 0
