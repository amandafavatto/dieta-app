# 📋 Checklist de Instalação - Calculadora de Macros

## 🔧 Pré-requisitos

### ✅ Verificações Iniciais
- [ ] **Python 3.7 ou superior** instalado no sistema
  - Execute: `python --version` ou `py --version`
  - Se não tiver, baixe de: https://python.org/downloads/
- [ ] **pip** (gerenciador de pacotes) funcionando
  - Execute: `pip --version`
- [ ] **Git** (opcional, se clonar repositório)
- [ ] **Conexão com internet** para download de dependências

### 💻 Sistema Operacional
- [ ] **Windows**: Testado no Windows 10/11
- [ ] **Linux/Mac**: Compatível com comandos adaptados

---

## 🚀 Opção 1: Instalação Automatizada (Recomendada)

### ✅ Para Windows
- [ ] **1. Setup inicial** (apenas primeira vez):
  ```bash
  setup.bat
  ```
  - [ ] Criará ambiente virtual (`venv/`)
  - [ ] Instalará todas as dependências
  - [ ] Configurará estrutura básica

- [ ] **2. Executar aplicação**:
  ```bash
  run.bat
  ```
  - [ ] Ativa ambiente virtual automaticamente
  - [ ] Inicia servidor Flask na porta 5000

- [ ] **3. Acessar aplicação**:
  - [ ] Abrir navegador em: `http://localhost:5000`

---

## 🔧 Opção 2: Instalação Manual Passo a Passo

### ✅ Etapa 1: Preparação do Ambiente
- [ ] **Navegar para diretório do projeto**:
  ```bash
  cd caminho/para/Dieta
  ```

- [ ] **Criar ambiente virtual**:
  ```bash
  py -m venv venv
  ```

- [ ] **Ativar ambiente virtual**:
  - **Windows**: `venv\Scripts\activate.bat`
  - **Linux/Mac**: `source venv/bin/activate`

- [ ] **Verificar ativação** (prompt deve mostrar `(venv)`):

### ✅ Etapa 2: Instalação das Dependências
- [ ] **Instalar pacotes Python**:
  ```bash
  pip install -r requirements.txt
  ```

- [ ] **Verificar instalação**:
  - [ ] Flask==3.0.3
  - [ ] Werkzeug==3.0.4
  - [ ] requests==2.31.0
  - [ ] python-dotenv==1.0.0
  - [ ] google-genai==1.39.0
  - [ ] Outras dependências listadas

### ✅ Etapa 3: Configuração Básica
- [ ] **Verificar estrutura de arquivos**:
  - [ ] `app.py` (aplicação principal)
  - [ ] `config.py` (configurações)
  - [ ] `config.env` (variáveis de ambiente)
  - [ ] `templates/` (interfaces web)
  - [ ] `static/` (arquivos estáticos)
  - [ ] `models/`, `services/`, `routes/` (módulos)

---

## 🤖 Opção 3: Configuração da API Google AI (Opcional)

### ✅ Para Planos Alimentares Personalizados com IA
- [ ] **1. Obter API Key**:
  - [ ] Acessar: https://aistudio.google.com/api-keys
  - [ ] Fazer login com conta Google
  - [ ] Clicar em "Create API Key"
  - [ ] Copiar a chave gerada

- [ ] **2. Configurar variável de ambiente**:
  - [ ] Editar arquivo `config.env`
  - [ ] Substituir: `GEMINI_API_KEY=sua_api_key_aqui`
  - [ ] **OU** configurar via terminal:
    - **Windows PowerShell**: `$env:GEMINI_API_KEY="sua_api_key_aqui"`
    - **Windows CMD**: `set GEMINI_API_KEY=sua_api_key_aqui`
    - **Linux/Mac**: `export GEMINI_API_KEY="sua_api_key_aqui"`

- [ ] **3. Executar instalação específica**:
  ```bash
  instalar_dependencias.bat
  ```

---

## ✅ Verificação de Funcionamento

### 🧪 Testes Básicos
- [ ] **Iniciar aplicação**:
  ```bash
  python app.py
  ```

- [ ] **Verificar se o servidor subiu**:
  - [ ] Mensagem: "Running on http://localhost:5000"
  - [ ] Sem erros no console

- [ ] **Testar interface web**:
  - [ ] Acessar: `http://localhost:5000`
  - [ ] Página inicial carrega corretamente
  - [ ] Formulário de cálculo visível

### 🎯 Teste Completo da Calculadora
- [ ] **Preencher formulário básico**:
  - [ ] Inserir dados pessoais (nome, idade, peso, altura)
  - [ ] Selecionar nível de atividade
  - [ ] Escolher objetivo (cutting/bulking/manutenção)
  - [ ] Definir preferências de refeições

- [ ] **Executar cálculo**:
  - [ ] Clicar em "Calcular Meus Macros"
  - [ ] Aguardar processamento
  - [ ] Verificar se resultados aparecem

- [ ] **Validar resultados**:
  - [ ] TMB calculado corretamente
  - [ ] TDEE baseado na atividade
  - [ ] Macros distribuídos por refeição
  - [ ] Horários das refeições definidos
  - [ ] PRÉ e PÓS treino identificados

### 🤖 Teste da API Google AI (se configurada)
- [ ] **Testar integração**:
  ```bash
  python test_gemini_api.py
  ```

- [ ] **Testar na interface**:
  - [ ] Após calcular macros, clicar em "🍽️ Gerar Plano Alimentar"
  - [ ] Aguardar resposta da IA (pode demorar 10-30 segundos)
  - [ ] Verificar se plano personalizado foi gerado

---

## 📱 Funcionalidades para Testar

### ✅ Interface Principal
- [ ] **Responsividade**:
  - [ ] Funciona bem em desktop
  - [ ] Adapta-se a dispositivos móveis
  - [ ] Botões e formulários acessíveis

- [ ] **Calculadora de Macros**:
  - [ ] Cálculos TMB corretos
  - [ ] Fatores de atividade aplicados
  - [ ] Objetivos influenciam calorias
  - [ ] Distribuição de macros por objetivo

- [ ] **Sistema de Timing**:
  - [ ] PRÉ TREINO 1h antes do treino
  - [ ] PÓS TREINO 30min após treino
  - [ ] Intervalos máximos de 3h entre refeições
  - [ ] Horários automáticos baseados na rotina

### ✅ Funcionalidades Avançadas (se disponíveis)
- [ ] **Biblioteca de Alimentos**: `http://localhost:5000/biblioteca-alimentos`
- [ ] **Cálculo Rápido**: `http://localhost:5000/calc-macros`
- [ ] **Área Administrativa** (se configurada)
- [ ] **Sistema de Substituições** (se implementado)

---

## 🔄 Sistema de Substituições - Checklist Detalhado

### ✅ Funcionalidades Implementadas
- [x] **Serviço Principal**: `FoodSubstitutionService` com 523 linhas
- [x] **Arquivo de Configuração**: `food_substitutions.json` com substituições pré-configuradas
- [x] **Interface Administrativa**: `admin_substitutions.html` completa
- [x] **Interface do Usuário**: `substitution_interface.html` com 3 abas funcionais
- [x] **API Endpoints**: `substitution_api.py` com 8 endpoints padronizados
- [x] **Nova Arquitetura**: 7 classes especializadas implementadas
- [x] **Documentação**: Documentação completa da funcionalidade

### 🔧 Funcionalidades Core Implementadas
- [x] **Adicionar Substituição**: Validação e persistência em JSON
- [x] **Remover Substituição**: Remoção segura com confirmação
- [x] **Calcular Equivalência**: Cálculo automático de quantidades
- [x] **Buscar Substituições**: Lista todas as substituições de um alimento
- [x] **Alimentos Similares**: Algoritmo de similaridade por macros
- [x] **Validação**: Verificação de existência dos alimentos
- [x] **Persistência**: Salvamento automático em JSON

### 🎯 Funcionalidades por Refeição (Implementadas)
- [x] **Substituições por Refeição**: Filtro por tipo de refeição
- [x] **Alimentos Similares por Refeição**: Busca contextualizada
- [x] **Sugestões por Refeição**: Recomendações específicas
- [x] **Validação por Refeição**: Verificação de disponibilidade
- [x] **Cálculo Equivalente por Macros**: Baseado em macros alvo
- [x] **Substituições por Categoria**: Alimentos da mesma categoria

### 🚧 Funcionalidades Pendentes/Incompletas
- [ ] **Integração com Plano Alimentar**: Substituições automáticas no plano
- [ ] **Histórico de Substituições**: Rastreamento de uso
- [ ] **Exportar/Importar Configurações**: Backup de substituições
- [ ] **Validação Nutricional Avançada**: Verificação de equilíbrio
- [ ] **Sugestões Inteligentes**: IA para recomendações
- [ ] **Substituições por Categoria Nutricional**: Agrupamento por tipo
- [ ] **Cache Inteligente**: Sistema de cache implementado mas não testado
- [ ] **Logging Estruturado**: Sistema de logs implementado mas não integrado

### 🔗 Integração com Sistema Principal
- [ ] **Rota Principal**: Integrar `/substitution` no `app.py`
- [ ] **Menu de Navegação**: Adicionar link no menu principal
- [ ] **Biblioteca de Alimentos**: Botão "🔄 Substituições" em cada alimento
- [ ] **Plano Alimentar**: Opção de substituir alimentos no plano
- [ ] **Dashboard**: Estatísticas de substituições mais usadas

### 🧪 Testes e Validação
- [x] **Teste Funcional**: `test_substitution_functionality.py` implementado
- [x] **Teste Nova Arquitetura**: `test_new_substitution_system.py` implementado
- [ ] **Testes de Integração**: Testar com sistema principal
- [ ] **Testes de Performance**: Validar velocidade de cálculos
- [ ] **Testes de Interface**: Validar responsividade
- [ ] **Testes de API**: Validar todos os endpoints

### 📊 Status Atual dos Testes
- **Total de Testes**: 9 testes implementados
- **Testes Passando**: 2 testes (22.2% de sucesso)
- **Problemas Identificados**: 7 testes falharam
- **Principais Issues**: Configuração, cache, cálculos, busca

### 🎨 Interface e UX
- [x] **Design Responsivo**: Bootstrap 5 implementado
- [x] **Navegação por Abas**: 3 funcionalidades principais
- [x] **Autocomplete**: Sugestões de alimentos
- [x] **Feedback Visual**: Loading, resultados, erros
- [x] **Cores Consistentes**: Gradiente laranja seguindo padrão
- [ ] **Acessibilidade**: Melhorar navegação por teclado
- [ ] **Mobile First**: Otimizar para dispositivos móveis

### 🔧 Configuração e Deploy
- [x] **Arquivo de Configuração**: `substitution_config.json` implementado
- [x] **Variáveis de Ambiente**: Configurações centralizadas
- [x] **Logs**: Sistema de logging implementado
- [ ] **Monitoramento**: Métricas de uso e performance
- [ ] **Backup Automático**: Backup das configurações
- [ ] **Versionamento**: Controle de versões das substituições

### 📈 Melhorias Futuras
- [ ] **Machine Learning**: IA para sugestões personalizadas
- [ ] **Análise Nutricional**: Comparação detalhada de nutrientes
- [ ] **Preferências do Usuário**: Histórico de substituições favoritas
- [ ] **Integração Externa**: APIs de alimentos externas
- [ ] **Relatórios**: Estatísticas de uso e eficácia
- [ ] **Notificações**: Alertas sobre substituições disponíveis

### 🚨 Problemas Conhecidos
- [ ] **Cache não funcional**: Sistema de cache implementado mas com problemas
- [ ] **Cálculos incorretos**: Alguns ratios calculados como 0
- [ ] **Busca sem resultados**: Algoritmo de similaridade não encontra alimentos
- [ ] **Configuração não salva**: Problemas ao salvar configurações
- [ ] **Integração incompleta**: Não integrado com sistema principal
- [ ] **Testes falhando**: 77.8% dos testes não passam

### 📋 Próximos Passos Prioritários
1. **Corrigir Testes**: Resolver os 7 testes que estão falhando
2. **Integrar com Sistema Principal**: Adicionar rotas e links
3. **Corrigir Cache**: Resolver problemas do sistema de cache
4. **Validar Cálculos**: Corrigir algoritmos de equivalência
5. **Testar Interface**: Validar funcionamento completo
6. **Documentar Uso**: Criar guia de uso para usuários

---

## 🆘 Solução de Problemas Comuns

### ❌ Problemas na Instalação
- [ ] **Erro "Python não encontrado"**:
  - Instalar Python do site oficial
  - Verificar se está no PATH do sistema

- [ ] **Erro "pip não encontrado"**:
  - Reinstalar Python com pip incluído
  - Usar `py -m pip` ao invés de `pip`

- [ ] **Erro de permissões**:
  - Executar terminal como administrador
  - Verificar antivírus não bloqueando

### ❌ Problemas na Execução
- [ ] **Porta 5000 ocupada**:
  - Fechar outros serviços na porta
  - Alterar porta em `config.py`

- [ ] **Erro de módulos não encontrados**:
  - Verificar se ambiente virtual está ativo
  - Reinstalar dependências: `pip install -r requirements.txt`

- [ ] **Erro de API Google AI**:
  - Verificar se API key está correta
  - Verificar conexão com internet
  - Verificar limites de uso da API

### ❌ Problemas na Interface
- [ ] **Página não carrega**:
  - Verificar se servidor está rodando
  - Limpar cache do navegador
  - Tentar em modo anônimo/privado

- [ ] **Cálculos incorretos**:
  - Verificar dados inseridos
  - Conferir implementação em `models/macro_calculator.py`

- [ ] **Erro JavaScript**:
  - Verificar console do navegador (F12)
  - Verificar se arquivos estáticos carregam

---

## 📊 Arquivos de Configuração para Verificar

### ✅ Arquivos Essenciais
- [ ] `requirements.txt` - Lista de dependências
- [ ] `config.py` - Configurações da aplicação
- [ ] `config.env` - Variáveis de ambiente
- [ ] `app.py` - Aplicação Flask principal

### ✅ Scripts de Automação
- [ ] `setup.bat` - Setup inicial automático
- [ ] `run.bat` - Execução automática
- [ ] `instalar_dependencias.bat` - Instalação com configuração API

### ✅ Testes Disponíveis
- [ ] `test_gemini_api.py` - Teste da API Google AI
- [ ] `test_refeicoes.py` - Teste do sistema de refeições
- [ ] `teste_api_completo.py` - Teste completo da API
- [ ] `teste_rapido_api.py` - Teste rápido

---

## 🎉 Instalação Concluída com Sucesso

### ✅ Verificação Final
- [ ] **Aplicação rodando** em `http://localhost:5000`
- [ ] **Cálculos funcionando** corretamente
- [ ] **Interface responsiva** em diferentes dispositivos
- [ ] **API configurada** (se aplicável)
- [ ] **Testes passando** sem erros

### 🚀 Próximos Passos
- [ ] Explorar todas as funcionalidades
- [ ] Testar com diferentes perfis de usuário
- [ ] Personalizar configurações conforme necessário
- [ ] Fazer backup das configurações importantes

---

## 📞 Suporte e Documentação

### 📚 Documentação Adicional
- [ ] `docs/README.md` - Documentação completa
- [ ] `docs/DOCUMENTACAO_FUNCIONAL.md` - Funcionalidades detalhadas
- [ ] `docs/CONFIGURACAO_API_GOOGLE_AI.md` - Config específica da API
- [ ] `docs/REGRAS_DE_NEGOCIO_DETALHADAS.md` - Regras de negócio

### ⚠️ Importante
- Esta é uma aplicação educacional e de referência
- Para uso profissional, consulte sempre um nutricionista qualificado
- Mantenha suas API keys seguras e privadas
- Faça backups regulares das configurações personalizadas

---

**✅ Checklist criado em: {{ data_atual }}**
**🔄 Última atualização: {{ data_atualizacao }}**

---

*Desenvolvido com ❤️ usando Python e Flask*
