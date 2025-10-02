# Configuração da API Gemini - Documentação Oficial

## Visão Geral

Este projeto foi atualizado para usar a biblioteca oficial do Google AI (`google-genai`) conforme a documentação oficial disponível em: https://ai.google.dev/gemini-api/docs/quickstart?hl=pt-br

## Principais Mudanças Implementadas

### 1. Biblioteca Oficial
- **Antes**: Uso de requisições HTTP diretas para a API
- **Agora**: Uso da biblioteca oficial `google-genai==1.0.0`

### 2. Configuração da API Key
- **Antes**: `GOOGLE_AI_API_KEY` no arquivo `config.env`
- **Agora**: `GEMINI_API_KEY` no arquivo `config.env` (conforme documentação)

### 3. Implementação da API
- **Antes**: Múltiplos endpoints e tratamento manual de erros
- **Agora**: Uso do cliente oficial com configurações padronizadas

## Configuração Passo a Passo

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Obter API Key
1. Acesse: https://aistudio.google.com/api-keys
2. Crie uma nova API key
3. Copie a chave gerada

### 3. Configurar no Projeto
Edite o arquivo `config.env`:
```env
GEMINI_API_KEY=sua_api_key_aqui
```

### 4. Testar a Integração
```bash
python test_gemini_api.py
```

## Implementação Técnica

### Código Principal (app.py)
```python
from google import genai

# Configuração da API
api_key = os.getenv('GEMINI_API_KEY')
client = genai.Client()

# Uso da API
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config={
        "temperature": 0.7,
        "topK": 40,
        "topP": 0.95,
        "maxOutputTokens": 2048,
        "thinkingConfig": {
            "thinkingBudget": 0  # Desabilita o pensamento para velocidade
        }
    }
)
```

### Características da Implementação

1. **Modelo**: `gemini-2.5-flash` (mais rápido e eficiente)
2. **Configurações Otimizadas**:
   - `temperature`: 0.7 (criatividade balanceada)
   - `maxOutputTokens`: 2048 (respostas detalhadas)
   - `thinkingBudget`: 0 (desabilita pensamento para velocidade)

3. **Fallback Inteligente**: Se a API falhar, usa sistema alternativo

## Vantagens da Nova Implementação

### ✅ Conformidade com Documentação
- Segue exatamente as especificações oficiais do Google
- Usa a biblioteca recomendada pela documentação

### ✅ Melhor Performance
- Cliente otimizado para comunicação com a API
- Configurações específicas para o modelo Gemini 2.5 Flash

### ✅ Maior Confiabilidade
- Tratamento de erros mais robusto
- Fallback automático em caso de falha

### ✅ Facilidade de Manutenção
- Código mais limpo e organizado
- Menos dependências externas

## Teste da Integração

O arquivo `test_gemini_api.py` foi criado para testar:

1. **Conexão Básica**: Verifica se a API key está funcionando
2. **Geração de Conteúdo**: Testa a criação de respostas
3. **Plano Alimentar**: Testa especificamente a funcionalidade do projeto

### Executar Teste
```bash
python test_gemini_api.py
```

### Resultado Esperado
```
🧪 TESTE DA INTEGRAÇÃO COM API GEMINI
==================================================
✅ API Key encontrada: AIzaSyAVM...
🔄 Testando conexão com a API Gemini...
✅ Conexão com API Gemini bem-sucedida!
📝 Resposta da IA: [resposta da IA]

🔄 Testando geração de plano alimentar...
✅ Plano alimentar gerado com sucesso!

🎉 TODOS OS TESTES PASSARAM!
✅ A integração com a API Gemini está funcionando corretamente.
```

## Solução de Problemas

### Erro: "GEMINI_API_KEY não encontrada"
- Verifique se o arquivo `config.env` existe
- Confirme se a variável está nomeada corretamente: `GEMINI_API_KEY`

### Erro: "ModuleNotFoundError: No module named 'google'"
- Execute: `pip install google-genai==1.0.0`

### Erro: "API key inválida"
- Verifique se a API key está correta no Google AI Studio
- Confirme se a API key tem permissões adequadas

### Erro: "Cota excedida"
- Aguarde a renovação da cota (geralmente diária)
- Considere usar o fallback interno do sistema

## Recursos Utilizados

- **Documentação Oficial**: https://ai.google.dev/gemini-api/docs/quickstart?hl=pt-br
- **Biblioteca**: `google-genai==1.0.0`
- **Modelo**: `gemini-2.5-flash`
- **Configuração**: Conforme especificações oficiais

## Status da Implementação

✅ **Concluído**: Integração com API Gemini conforme documentação oficial
✅ **Concluído**: Configuração de API key padronizada
✅ **Concluído**: Implementação usando biblioteca oficial
✅ **Concluído**: Sistema de fallback mantido
✅ **Concluído**: Testes de integração criados
✅ **Concluído**: Documentação atualizada
