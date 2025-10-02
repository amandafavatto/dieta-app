# 🍎 Dieta App - Gerador de Planos Alimentares com IA

Uma aplicação web moderna que utiliza inteligência artificial (Google Gemini) para gerar planos alimentares personalizados baseados nas necessidades nutricionais do usuário.

## ✨ Funcionalidades

- 🤖 **Geração de Planos Alimentares com IA** - Utiliza Google Gemini para criar dietas personalizadas
- 📊 **Cálculo de Macronutrientes** - Calcula proteínas, carboidratos e gorduras automaticamente
- 🥗 **Biblioteca de Alimentos** - Base de dados extensa com informações nutricionais
- 🔄 **Sistema de Substituições** - Sugere alternativas para alimentos
- 👨‍💼 **Painel Administrativo** - Interface para gerenciar alimentos e configurações
- 📱 **Interface Responsiva** - Funciona perfeitamente em desktop e mobile

## 🚀 Tecnologias Utilizadas

- **Backend**: Python Flask
- **IA**: Google Gemini API
- **Frontend**: HTML, CSS, JavaScript
- **Deployment**: Render.com
- **Banco de Dados**: JSON (arquivos locais)

## 📋 Pré-requisitos

- Python 3.8+
- Conta no Google AI Studio (para API key)
- Git (para versionamento)

## 🛠️ Instalação Local

### 1. Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/dieta-app.git
cd dieta-app
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente
Copie o arquivo `env.example` para `.env` e configure:
```bash
cp env.example .env
```

Edite o arquivo `.env`:
```env
GEMINI_API_KEY=sua_chave_gemini_aqui
SECRET_KEY=sua_chave_secreta_aqui
ADMIN_LOGIN=seu_usuario_admin
ADMIN_PASSWORD=sua_senha_admin
```

### 4. Execute a aplicação
```bash
python app.py
```

A aplicação estará disponível em: http://localhost:5000

## 🌐 Deployment no Render

### 1. Conecte seu repositório
- Acesse [Render.com](https://render.com)
- Conecte seu repositório GitHub

### 2. Configure o serviço
- **Tipo**: Web Service
- **Environment**: Python 3
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`

### 3. Configure as variáveis de ambiente
```env
GEMINI_API_KEY=sua_chave_gemini_aqui
SECRET_KEY=sua_chave_secreta_aqui
ADMIN_LOGIN=seu_usuario_admin
ADMIN_PASSWORD=sua_senha_admin
FLASK_ENV=production
FLASK_DEBUG=false
```

## 🔑 Obter API Key do Google Gemini

1. Acesse [Google AI Studio](https://aistudio.google.com/api-keys)
2. Clique em "Create API Key"
3. Copie a chave gerada
4. Configure no arquivo `.env` ou nas variáveis de ambiente do Render

## 📁 Estrutura do Projeto

```
dieta-app/
├── app.py                 # Aplicação principal Flask
├── config.py             # Configurações da aplicação
├── requirements.txt      # Dependências Python
├── Procfile             # Configuração para Render
├── render.yaml          # Configuração Render
├── .gitignore           # Arquivos ignorados pelo Git
├── routes/              # Rotas da aplicação
│   ├── main.py
│   ├── api.py
│   ├── admin.py
│   └── food_library.py
├── services/            # Serviços da aplicação
│   ├── api_service.py
│   ├── meal_plan_service.py
│   └── ...
├── models/              # Modelos de dados
├── templates/           # Templates HTML
├── static/              # Arquivos estáticos (CSS, JS)
├── food_library.json    # Biblioteca de alimentos
└── food_substitutions.json # Substituições de alimentos
```

## 🧪 Testes

Execute os testes para verificar se tudo está funcionando:

```bash
# Teste de conexão com Gemini
python test_gemini_connection.py

# Teste de integração completa
python test_complete_integration.py
```

## 🔒 Segurança

- ✅ Credenciais protegidas por variáveis de ambiente
- ✅ Validação de entrada de dados
- ✅ Configuração segura para produção
- ✅ Logs de auditoria

## 📞 Suporte

Se encontrar problemas:

1. Verifique se todas as variáveis de ambiente estão configuradas
2. Confirme se a API key do Gemini está válida
3. Consulte os logs da aplicação
4. Abra uma issue no GitHub

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature
3. Fazer commit das mudanças
4. Abrir um Pull Request

---

**Desenvolvido com ❤️ para ajudar pessoas a terem uma alimentação mais saudável!**
