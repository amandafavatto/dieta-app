# Configuração da API do Google AI Studio

## Como configurar a API key para gerar planos alimentares personalizados

### Passo 1: Obter a API Key
1. Acesse o site do Google AI Studio: https://aistudio.google.com/api-keys
2. Faça login com sua conta Google
3. Clique em "Create API Key" (Criar Chave de API)
4. Copie a chave gerada

### Passo 2: Configurar a variável de ambiente

#### No Windows (PowerShell):
```powershell
$env:GOOGLE_AI_API_KEY="sua_api_key_aqui"
```

#### No Windows (CMD):
```cmd
set GOOGLE_AI_API_KEY=sua_api_key_aqui
```

#### No Linux/Mac:
```bash
export GOOGLE_AI_API_KEY="sua_api_key_aqui"
```

### Passo 3: Verificar se está funcionando
1. Execute a aplicação: `python app.py`
2. Calcule seus macros na calculadora
3. Clique no botão "🍽️ Gerar Plano Alimentar Personalizado"
4. Se a API key estiver configurada corretamente, você receberá um plano detalhado gerado pela IA

### Nota Importante
- Sem a API key configurada, o sistema ainda funcionará, mas retornará um plano básico pré-definido
- A API key permite gerar planos alimentares personalizados e detalhados usando inteligência artificial
- Mantenha sua API key segura e não a compartilhe publicamente

### Solução de Problemas
- **Erro de conexão**: Verifique sua conexão com a internet
- **Erro de API**: Verifique se a API key está correta e ativa
- **Timeout**: A requisição pode demorar alguns segundos, seja paciente

### Limites da API
- A API do Google AI Studio tem limites de uso gratuitos
- Consulte a documentação oficial para mais detalhes sobre limites e preços
