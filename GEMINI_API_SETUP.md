# 🔑 GUIA PARA RESTAURAR CONEXÃO COM GEMINI API

## 🚨 **PROBLEMA IDENTIFICADO**
A conexão com a API do Gemini foi perdida porque removemos a chave hardcoded por questões de segurança. Agora precisamos configurar a chave corretamente.

## 📋 **SOLUÇÕES DISPONÍVEIS**

### **OPÇÃO 1: Configurar para Desenvolvimento Local** ⭐ (Recomendado)

1. **Obter nova API Key:**
   - Acesse: https://aistudio.google.com/api-keys
   - Clique em "Create API Key"
   - Copie a chave gerada

2. **Configurar no arquivo `config.env`:**
   ```bash
   # Substitua 'your_gemini_api_key_here' pela sua chave real
   GEMINI_API_KEY=AIzaSy...sua_chave_aqui
   ```

3. **Testar a conexão:**
   ```bash
   python test_gemini_api.py
   ```

### **OPÇÃO 2: Configurar Variável de Ambiente do Sistema**

1. **Windows (PowerShell):**
   ```powershell
   $env:GEMINI_API_KEY="sua_chave_aqui"
   ```

2. **Windows (CMD):**
   ```cmd
   set GEMINI_API_KEY=sua_chave_aqui
   ```

3. **Linux/Mac:**
   ```bash
   export GEMINI_API_KEY="sua_chave_aqui"
   ```

### **OPÇÃO 3: Configurar para Produção (Render)**

1. **No painel do Render:**
   - Acesse seu serviço
   - Vá em "Environment"
   - Adicione: `GEMINI_API_KEY` = `sua_chave_aqui`

## 🔧 **CONFIGURAÇÃO RÁPIDA**

### **Para Teste Imediato:**
```bash
# 1. Edite o arquivo config.env
# 2. Substitua a linha:
GEMINI_API_KEY=your_gemini_api_key_here
# Por:
GEMINI_API_KEY=sua_chave_real_aqui

# 3. Teste:
python test_gemini_api.py
```

## ⚠️ **PROBLEMAS COMUNS E SOLUÇÕES**

### **1. "API key not valid"**
- ✅ **Causa**: Chave inválida ou expirada
- ✅ **Solução**: Gerar nova chave no Google AI Studio

### **2. "Quota exceeded"**
- ✅ **Causa**: Limite de uso atingido
- ✅ **Solução**: Aguardar reset mensal ou configurar billing

### **3. "Model not found"**
- ✅ **Causa**: Modelo desatualizado
- ✅ **Solução**: Já corrigido no código (usa gemini-2.5-flash)

## 🎯 **PRÓXIMOS PASSOS**

1. **Escolha uma das opções acima**
2. **Configure a API key**
3. **Teste a conexão**
4. **Continue com o deployment no Render**

## 📞 **PRECISA DE AJUDA?**

Se precisar de ajuda para:
- Obter nova API key
- Configurar variáveis de ambiente
- Resolver problemas de quota
- Testar a conexão

Me avise que posso ajudar com qualquer uma dessas etapas!

---
**Status**: 🔧 Aguardando configuração da API key
