# 🚀 GUIA COMPLETO - CRIAR REPOSITÓRIO GITHUB

## 📋 **PASSO A PASSO PARA CRIAR O REPOSITÓRIO**

### **PASSO 1: Instalar Git** ⚠️ **NECESSÁRIO**

1. **Baixar Git:**
   - Acesse: https://git-scm.com/download/win
   - Baixe e instale o Git para Windows

2. **Verificar instalação:**
   ```bash
   git --version
   ```

### **PASSO 2: Criar Repositório no GitHub**

1. **Acesse GitHub:**
   - Vá para: https://github.com
   - Faça login na sua conta

2. **Criar novo repositório:**
   - Clique no botão **"New"** (verde)
   - **Repository name**: `dieta-app`
   - **Description**: `Aplicação web para geração de planos alimentares com IA`
   - **Visibility**: Public (gratuito) ou Private
   - ✅ **NÃO** marque "Add a README file"
   - ✅ **NÃO** marque "Add .gitignore"
   - ✅ **NÃO** marque "Choose a license"
   - Clique em **"Create repository"**

### **PASSO 3: Configurar Git Local**

Após instalar o Git, execute estes comandos no PowerShell:

```bash
# 1. Configurar Git (substitua pelos seus dados)
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@exemplo.com"

# 2. Inicializar repositório
git init

# 3. Adicionar arquivos
git add .

# 4. Fazer commit inicial
git commit -m "Initial commit: Aplicação Dieta pronta para deployment"

# 5. Conectar ao GitHub (substitua pela sua URL)
git remote add origin https://github.com/SEU_USUARIO/dieta-app.git

# 6. Fazer push
git branch -M main
git push -u origin main
```

## 📁 **ARQUIVOS QUE SERÃO INCLUÍDOS**

### **✅ Arquivos Incluídos:**
- `app.py` - Aplicação principal
- `config.py` - Configurações
- `requirements.txt` - Dependências
- `Procfile` - Configuração Render
- `render.yaml` - Configuração Render
- `.gitignore` - Proteção de arquivos
- `routes/` - Rotas da aplicação
- `services/` - Serviços
- `models/` - Modelos
- `templates/` - Templates HTML
- `static/` - Arquivos estáticos
- `food_library.json` - Biblioteca de alimentos
- `food_substitutions.json` - Substituições
- `env.example` - Template de variáveis

### **❌ Arquivos Excluídos (pelo .gitignore):**
- `config.env` - Arquivo com credenciais
- `venv/` - Ambiente virtual
- `__pycache__/` - Cache Python
- `logs/` - Logs locais
- `backup_*/` - Arquivos de backup

## 🔑 **CONFIGURAÇÃO DE CREDENCIAIS**

### **Para GitHub:**
- Use seu **username** e **email** do GitHub
- Para autenticação, use **Personal Access Token**

### **Para Render:**
- Configure as variáveis de ambiente:
  ```bash
  GEMINI_API_KEY=sua_chave_gemini_aqui
  SECRET_KEY=04e4b888d0da5690802db7ee22c9cfb6d05698aa0d0af835fad78d056c4abe5e
  ADMIN_LOGIN=seu_usuario_admin
  ADMIN_PASSWORD=9#41PHktteLUno4F
  FLASK_ENV=production
  FLASK_DEBUG=false
  ```

## 🎯 **PRÓXIMOS PASSOS APÓS CRIAR REPOSITÓRIO**

1. **✅ Repositório criado no GitHub**
2. **✅ Arquivos enviados para GitHub**
3. **🔄 Conectar ao Render**
4. **🔄 Configurar variáveis de ambiente**
5. **🔄 Deploy automático**

## 🚨 **PROBLEMAS COMUNS**

| Problema | Solução |
|----------|---------|
| Git não encontrado | Instalar Git do site oficial |
| Erro de autenticação | Usar Personal Access Token |
| Arquivo muito grande | Verificar .gitignore |
| Push rejeitado | Verificar permissões do repositório |

## 📞 **PRECISA DE AJUDA?**

Se tiver dificuldade com:
- Instalação do Git
- Criação do repositório
- Configuração de credenciais
- Comandos Git

Me avise que posso ajudar com qualquer etapa!

---

**Status**: 🔧 Aguardando instalação do Git e criação do repositório
