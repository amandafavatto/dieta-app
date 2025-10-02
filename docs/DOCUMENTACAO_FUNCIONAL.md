# 📋 Documentação Funcional - Calculadora de Macros

## 🎯 Visão Geral da Aplicação

A **Calculadora de Macros** é uma aplicação web desenvolvida em Python/Flask que calcula macronutrientes personalizados baseados em dados individuais, objetivos específicos e horários de treino. A aplicação utiliza metodologia científica para fornecer dietas otimizadas com distribuição estratégica de refeições.

---

## 🏗️ Arquitetura da Aplicação

### **Tecnologias Utilizadas**
- **Backend**: Python 3.x + Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Estilo**: CSS Grid, Flexbox, Gradientes modernos
- **Ambiente**: Python Virtual Environment (venv)

### **Estrutura de Arquivos**
```
ProjetoCursor/
├── app.py                 # Aplicação Flask principal
├── requirements.txt       # Dependências Python
├── templates/
│   └── index.html        # Interface web
├── venv/                 # Ambiente virtual
├── setup.bat             # Script de configuração
├── run.bat               # Script de execução
└── README.md             # Documentação básica
```

---

## 🧮 Classe MacroCalculator - Regras de Negócio

### **1. Cálculo de TMB (Taxa Metabólica Basal)**

**Fórmula Mifflin-St Jeor:**
- **Homens**: `TMB = 10 × peso + 6.25 × altura - 5 × idade + 5`
- **Mulheres**: `TMB = 10 × peso + 6.25 × altura - 5 × idade - 161`

**Parâmetros:**
- `peso`: Peso corporal em kg
- `altura`: Altura em cm
- `idade`: Idade em anos
- `sexo`: 'masculino' ou 'feminino'

### **2. Cálculo de TDEE (Gasto Energético Total)**

**Fórmula:** `TDEE = TMB × Fator de Atividade`

**Fatores de Atividade:**
- **Sedentário**: 1.2 (sem exercício)
- **Leve**: 1.375 (1-3 dias/semana)
- **Moderado**: 1.55 (3-5 dias/semana)
- **Intenso**: 1.725 (6-7 dias/semana)
- **Muito Intenso**: 1.9 (2x por dia)

### **3. Ajuste de Calorias por Objetivo**

#### **Cutting (Perda de Gordura)**
- **Déficits específicos por nível de atividade:**
  - Sedentário: -30% das calorias
  - Leve: -22% das calorias
  - Moderado: -25% das calorias
  - Intenso: -30% das calorias
  - Muito Intenso: -30% das calorias

#### **Bulking (Ganho de Massa)**
- **Superávit**: +10% das calorias do TDEE

#### **Manutenção**
- **Sem ajuste**: Mantém o TDEE calculado

### **4. Distribuição de Macros por Objetivo**

#### **Cutting (Definição)**
- **Proteína**: 1.9g/kg de peso corporal
- **Carboidrato**: 3.0g/kg de peso corporal
- **Gordura**: 0.8g/kg de peso corporal

#### **Bulking (Volume)**
- **Proteína**: 2.0g/kg de peso corporal
- **Gordura**: 0.9g/kg de peso corporal
- **Carboidrato**: 
  - Esforço Médio: 4.0g/kg de peso corporal
  - Alto Esforço: 7.0g/kg de peso corporal

#### **Manutenção**
- **Proteína**: 1.8g/kg de peso corporal
- **Carboidrato**: 3.5g/kg de peso corporal
- **Gordura**: 0.85g/kg de peso corporal

---

## 🍽️ Sistema Inteligente de Distribuição de Refeições

### **1. Cenários de Cronograma**

A aplicação identifica automaticamente 4 cenários baseados nos horários informados:

#### **Cenário 1: Treino Cedo**
- **Condição**: Treino até 2h após acordar
- **Refeições**: Café da manhã, Almoço, Lanche da tarde, Jantar, Ceia
- **Características**: PRÉ TREINO substitui café da manhã se necessário

#### **Cenário 2: Treino Tarde**
- **Condição**: Treino entre 12h e 18h
- **Refeições**: Café da manhã, Lanche da manhã, Almoço, Jantar, Ceia
- **Características**: Distribuição equilibrada ao longo do dia

#### **Cenário 3: Treino Noturno**
- **Condição**: Treino após 18h
- **Refeições**: Café da manhã, Lanche da manhã, Almoço, Lanche da tarde, Jantar
- **Características**: **SEM CEIA** para evitar refeição próxima ao sono

#### **Cenário Especial: Acorda Tarde**
- **Condição**: Acorda após 08:00 e não treina de manhã
- **Refeições**: Café da manhã, Almoço, Lanche da tarde, Jantar, Ceia
- **Características**: Cronograma adaptado para rotina noturna

### **2. Intervalos de Refeições**

- **Intervalo padrão**: 3h30 entre refeições
- **Máximo**: 3h entre refeições para manter metabolismo ativo
- **Flexibilidade**: Sistema ajusta automaticamente baseado na rotina

### **3. Timing Estratégico de Treino**

#### **PRÉ TREINO**
- **Horário**: 1h antes do treino informado
- **Foco**: Carboidratos elevados (180% do normal)
- **Proteína**: Reduzida (50% do normal)
- **Gordura**: Reduzida (30% do normal)
- **Calorias**: 15% do total diário
- **Objetivo**: Energia rápida e sustentada

#### **PÓS TREINO**
- **Horário**: 30 minutos após o treino
- **Foco**: Proteína elevada (250% do normal)
- **Carboidrato**: Moderado (80% do normal)
- **Gordura**: Moderada (60% do normal)
- **Calorias**: 20% do total diário
- **Objetivo**: Recuperação muscular e reposição de glicogênio

### **4. Distribuição de Macros por Tipo de Refeição**

#### **Café da Manhã** ☀️
- **Proteína**: Normal (1.0x)
- **Carboidrato**: +30% (1.3x)
- **Gordura**: -20% (0.8x)
- **Calorias**: 20% do total

#### **Almoço** 🍽️
- **Proteína**: +20% (1.2x)
- **Carboidrato**: +10% (1.1x)
- **Gordura**: Normal (1.0x)
- **Calorias**: 25% do total

#### **Jantar** 🌙
- **Proteína**: +30% (1.3x)
- **Carboidrato**: -30% (0.7x)
- **Gordura**: +20% (1.2x)
- **Calorias**: 20% do total

#### **Lanches** 🥜
- **Distribuição**: Equilibrada
- **Calorias**: 10% cada

#### **Ceia** 🌃 (quando aplicável)
- **Proteína**: +50% (1.5x)
- **Carboidrato**: -50% (0.5x)
- **Gordura**: +10% (1.1x)
- **Calorias**: 15% do total

---

## 🔄 Fluxo de Funcionamento da Aplicação

### **1. Entrada de Dados**
1. **Dados Pessoais**: Nome, email, sexo, idade, altura, peso
2. **Atividade**: Nível de atividade física
3. **Objetivo**: Cutting, Bulking ou Manutenção
4. **Esforço**: Nível de esforço (apenas para Bulking)
5. **Horários**: Acordar, treino, dormir

### **2. Processamento**
1. **Cálculo TMB**: Usando fórmula Mifflin-St Jeor
2. **Cálculo TDEE**: Aplicando fator de atividade
3. **Ajuste de Calorias**: Baseado no objetivo
4. **Cálculo de Macros**: Distribuição por objetivo
5. **Identificação de Cenário**: Baseado nos horários
6. **Geração de Cronograma**: Refeições com intervalos de 3h30
7. **Distribuição de Macros**: Proporcional entre refeições

### **3. Saída de Resultados**
1. **Resumo**: TMB, TDEE, calorias totais, macros totais
2. **Cronograma**: Horários específicos de cada refeição
3. **Distribuição**: Macros individuais por refeição
4. **Identificação Visual**: PRÉ/PÓS TREINO destacados

---

## 🎨 Interface e Experiência do Usuário

### **1. Design Responsivo**
- **Desktop**: Layout em grid com múltiplas colunas
- **Mobile**: Layout adaptativo em coluna única
- **Cores**: Gradientes modernos e esquema de cores consistente

### **2. Identificação Visual**
- **PRÉ TREINO**: Destaque laranja com borda especial
- **PÓS TREINO**: Destaque verde com borda especial
- **Refeições Normais**: Estilo padrão com borda azul

### **3. Validação de Formulário**
- **Campos obrigatórios**: Validação HTML5
- **Faixas de valores**: Limites mínimos e máximos
- **Campos condicionais**: Nível de esforço apenas para Bulking

---

## 🔧 Endpoints da API

### **GET /** 
- **Função**: Exibe a interface principal
- **Retorno**: Template HTML da calculadora

### **POST /calculate**
- **Função**: Processa dados e calcula macros
- **Entrada**: JSON com dados do formulário
- **Retorno**: JSON com resultados calculados

**Estrutura de Entrada:**
```json
{
  "nome": "string",
  "email": "string",
  "sexo": "masculino|feminino",
  "idade": "number",
  "altura": "number",
  "peso": "number",
  "nivel_atividade": "sedentario|leve|moderado|intenso|muito_intenso",
  "objetivo": "cutting|bulking|manutencao",
  "nivel_esforco": "medio|alto",
  "horario_acordar": "HH:MM",
  "horario_treino": "HH:MM"
}
```

**Estrutura de Saída:**
```json
{
  "nome": "string",
  "tmb": "number",
  "tdee": "number",
  "total_macros": {
    "protein": "number",
    "carbs": "number",
    "fat": "number",
    "calories": "number"
  },
  "meals": [
    {
      "title": "string",
      "subtitle": "string",
      "time": "HH:MM",
      "type": "string",
      "protein": "number",
      "carbs": "number",
      "fat": "number",
      "calories": "number"
    }
  ],
  "objetivo": "string",
  "nivel_atividade": "string"
}
```

---

## ⚙️ Configurações e Dependências

### **Dependências Python (requirements.txt)**
```
Flask==3.0.3
Werkzeug==3.0.4
blinker==1.8.2
click==8.1.7
colorama==0.4.6
itsdangerous==2.2.0
Jinja2==3.1.4
MarkupSafe==2.1.5
```

### **Configurações da Aplicação**
- **Debug**: Habilitado para desenvolvimento
- **Host**: 0.0.0.0 (acesso externo)
- **Porta**: 5000
- **Charset**: UTF-8 para suporte a caracteres especiais
- **JSON**: Pretty print habilitado

---

## 🧪 Regras de Validação

### **1. Validação de Entrada**
- **Idade**: Entre 16 e 100 anos
- **Altura**: Entre 140 e 220 cm
- **Peso**: Entre 40 e 200 kg
- **Horários**: Formato HH:MM válido
- **Email**: Formato de email válido

### **2. Validação de Lógica**
- **Horário de treino**: Não pode ser igual ao horário de acordar
- **Intervalos**: Máximo 3h entre refeições
- **Soma de macros**: Deve totalizar exatamente os valores calculados

### **3. Tratamento de Erros**
- **Campos obrigatórios**: Validação no frontend e backend
- **Erros de cálculo**: Retorno de mensagem de erro estruturada
- **Exceções**: Captura e tratamento de erros inesperados

---

## 📊 Exemplo Prático de Funcionamento

### **Cenário de Teste:**
- **Perfil**: João, 25 anos, 180cm, 80kg, masculino
- **Atividade**: Moderado (3-5 dias/semana)
- **Objetivo**: Bulking com esforço médio
- **Rotina**: Acorda 06:00, treina 07:30

### **Cálculos Gerados:**
1. **TMB**: 1.800 kcal
2. **TDEE**: 2.790 kcal (1.800 × 1.55)
3. **Calorias Objetivo**: 3.069 kcal (2.790 × 1.1)
4. **Macros Diários**:
   - Proteína: 160g (80kg × 2.0g/kg)
   - Carboidrato: 320g (80kg × 4.0g/kg)
   - Gordura: 72g (80kg × 0.9g/kg)

### **Cronograma Automático:**
- **06:30 - PRÉ TREINO**: Carboidratos elevados para energia
- **08:00 - PÓS TREINO**: Proteína elevada para recuperação
- **11:30 - Almoço**: Refeição principal do dia
- **15:00 - Lanche da Tarde**: Manutenção energética
- **18:30 - Jantar**: Finalização do dia

---

## 🔮 Funcionalidades Futuras Planejadas

### **Melhorias Técnicas**
- Integração com banco de dados para histórico
- Sistema de usuários e autenticação
- API REST completa
- Exportação de resultados em PDF

### **Funcionalidades Adicionais**
- Sugestões de alimentos por refeição
- Integração com aplicativos de fitness
- Cálculo de micronutrientes
- Acompanhamento de progresso
- Notificações de horários de refeição

### **Personalizações**
- Novos objetivos de dieta
- Algoritmos de cálculo alternativos
- Personalização de tipos de refeição
- Ajustes por preferências alimentares

---

## 📞 Suporte e Limitações

### **Aviso Importante**
Esta aplicação é educacional e de referência. Para uso profissional em nutrição, sempre consulte um nutricionista qualificado.

### **Limitações Conhecidas**
- Não considera condições médicas específicas
- Não substitui acompanhamento profissional
- Cálculos baseados em fórmulas gerais
- Não inclui análise de micronutrientes

### **Suporte Técnico**
- Documentação completa disponível
- Código fonte aberto e comentado
- Estrutura modular para fácil manutenção
- Logs de erro para debugging

---

**Desenvolvido com ❤️ usando Python e Flask**
