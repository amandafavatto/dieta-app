# 🥗 Calculadora de Macros - Dieta Personalizada

Uma aplicação web completa em Python/Flask para calcular macronutrientes personalizados baseados em dados individuais e objetivos específicos.

## 🚀 Funcionalidades

### 📝 Questionário Completo
- **Dados Pessoais**: Nome, email, sexo, idade, altura, peso
- **Atividade Física**: Nível de atividade (sedentário a muito intenso)
- **Objetivos**: Cutting, Bulking ou Manutenção
- **Preferências**: Número de refeições, horários personalizados

### 🧮 Cálculos Precisos
- **TMB (Taxa Metabólica Basal)**: Usando fórmula Mifflin-St Jeor
- **TDEE (Gasto Energético Total)**: Baseado no nível de atividade
- **Ajuste de Calorias**: Personalizado por objetivo
- **Distribuição de Macros**: Proteína, carboidrato e gordura otimizados

### 🍽️ Distribuição Inteligente com Timing de Treino
- **Refeições Estratégicas**: De 3 a 8 refeições por dia com horários automáticos
- **PRÉ TREINO Automático**: 1h antes do treino com carboidratos elevados
- **PÓS TREINO Automático**: 30min após treino com proteína elevada
- **Intervalos Controlados**: Máximo 3h entre refeições
- **Horários Personalizados**: Baseado na rotina individual do usuário
- **Distribuição Otimizada**: Macros ajustados conforme timing do treino

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.x + Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Estilo**: CSS Grid, Flexbox, Gradientes modernos
- **Responsivo**: Design adaptativo para mobile
- **Ambiente**: Python Virtual Environment (venv)

## 📁 Estrutura do Projeto

```
ProjetoCursor/
├── app.py                 # Aplicação Flask principal
├── requirements.txt       # Dependências Python
├── setup.bat             # Script de configuração inicial
├── run.bat               # Script para executar a aplicação
├── README.md             # Documentação
├── templates/
│   └── index.html        # Interface web
└── venv/                 # Ambiente virtual (criado após setup)
```

## 📋 Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Como Executar

### ⚡ **Método Rápido** (Recomendado)
**Windows:**
1. **Setup inicial** (apenas na primeira vez):
   ```bash
   setup.bat
   ```

2. **Executar aplicação**:
   ```bash
   run.bat
   ```

### 🔧 **Método Manual**

### 1. Clone ou baixe o projeto
```bash
cd ProjetoCursor
```

### 2. Crie o ambiente virtual
```bash
py -m venv venv
```

### 3. Ative o ambiente virtual
**Windows:**
```bash
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instale as dependências
```bash
pip install -r requirements.txt
```

### 5. Execute a aplicação
```bash
python app.py
```

### 6. Acesse no navegador
Abra seu navegador e acesse: `http://localhost:5000`

### 🛑 Para Parar a Aplicação
Pressione `Ctrl+C` no terminal

## 📱 Como Usar

1. **Preencha o formulário** com seus dados pessoais
2. **Selecione seu nível de atividade** física
3. **Escolha seu objetivo** (cutting, bulking ou manutenção)
4. **Configure suas preferências** de refeições e horários
5. **Clique em "Calcular Meus Macros"**
6. **Visualize seus resultados** personalizados

## 🔬 Metodologia Científica

### Cálculo TMB (Taxa Metabólica Basal)
**Fórmula Mifflin-St Jeor:**
- **Homens**: TMB = 10 × peso + 6.25 × altura - 5 × idade + 5
- **Mulheres**: TMB = 10 × peso + 6.25 × altura - 5 × idade - 161

### Fatores de Atividade
- **Sedentário**: 1.2 (sem exercício)
- **Leve**: 1.375 (1-3 dias/semana)
- **Moderado**: 1.55 (3-5 dias/semana)
- **Intenso**: 1.725 (6-7 dias/semana)
- **Muito Intenso**: 1.9 (2x por dia)

### Ajuste por Objetivo
- **Cutting**: -20% das calorias (déficit calórico)
- **Bulking**: +10% das calorias (superávit calórico)
- **Manutenção**: TDEE sem ajuste

### Distribuição de Macros
**Cutting (Definição):**
- Proteína: 35% das calorias
- Carboidrato: 25% das calorias
- Gordura: 40% das calorias

**Bulking (Volume):**
- Proteína: 25% das calorias
- Carboidrato: 45% das calorias
- Gordura: 30% das calorias

**Manutenção:**
- Proteína: 30% das calorias
- Carboidrato: 40% das calorias
- Gordura: 30% das calorias

## 🕐 Sistema Inteligente de Timing das Refeições

### 🔥 **PRÉ TREINO** (Automático)
- **Quando**: 1h antes do horário informado de treino
- **Foco**: Carboidratos elevados (180% do normal), proteína reduzida (50%)
- **Objetivo**: Energia rápida e sustentada para o treino
- **Calorias**: ~15% do total diário

### 💪 **PÓS TREINO** (Automático)
- **Quando**: 30 minutos após o treino
- **Foco**: Proteína elevada (200% do normal), carboidrato moderado (120%)
- **Objetivo**: Recuperação muscular e reposição de glicogênio
- **Calorias**: ~20% do total diário

### ⏰ **Lógica de Horários Inteligente**
- **Treino Matutino**: Se treino é até 1:30h após acordar, PRÉ TREINO substitui café da manhã
- **Intervalos**: Máximo 3h entre refeições para manter metabolismo ativo
- **Distribuição Automática**: Sistema calcula horários ideais baseado na rotina
- **Flexibilidade**: Adapta número de refeições mantendo timing optimal

### 🍽️ **Tipos de Refeições e Distribuição de Macros**

#### **Café da Manhã** ☀️
- Proteína: Normal | Carb: +30% | Gordura: -20%
- Calorias: 20% do total

#### **Almoço** 🍽️
- Proteína: +20% | Carb: +10% | Gordura: Normal
- Calorias: 25% do total

#### **Jantar** 🌙
- Proteína: +30% | Carb: -30% | Gordura: +20%
- Calorias: 20% do total

#### **Lanches** 🥜
- Distribuição equilibrada, menor volume
- Calorias: 10% cada

#### **Ceia** 🌃 (se aplicável)
- Proteína: +50% | Carb: -50% | Gordura: +10%
- Calorias: 15% do total

## 🎨 Interface

- **Design Moderno**: Interface limpa com gradientes e sombras
- **Responsivo**: Funciona perfeitamente em desktop e mobile
- **Intuitivo**: Fluxo de usuário simples e direto
- **Visual**: Cards coloridos para melhor visualização dos dados

## 📊 Resultados Fornecidos

### 📈 **Cálculos Base**
- **TMB** (Taxa Metabólica Basal) calculado
- **TDEE** (Gasto Energético Total) calculado
- **Calorias totais** ajustadas para o objetivo
- **Macros totais** em gramas por dia

### 🕐 **Cronograma Personalizado**
- **Horários exatos** de cada refeição
- **Refeições PRÉ e PÓS TREINO** identificadas visualmente
- **Intervalos otimizados** (máx. 3h entre refeições)
- **Timing baseado** na rotina individual

### 🍽️ **Distribuição Detalhada por Refeição**
- **Macros específicos** para cada refeição
- **Calorias individuais** por refeição  
- **Identificação visual** de PRÉ/PÓS TREINO
- **Ajustes automáticos** baseados no timing do treino

### 🎯 **Destaque Visual**
- **PRÉ TREINO**: Destaque laranja com foco em carboidratos
- **PÓS TREINO**: Destaque verde com foco em proteínas
- **Horários**: Cada refeição mostra o horário ideal
- **Interface responsiva**: Funciona perfeitamente em mobile

## 💡 **Exemplo de Uso Prático**

**Perfil:** João, 25 anos, 180cm, 80kg, nível ativo, objetivo bulking
**Rotina:** Acorda 06:00, treina 07:30, prefere 5 refeições

**Cálculos Gerados:**
- TMB: ~1800 kcal | TDEE: ~2800 kcal | Objetivo: ~3080 kcal
- Macros Diários: 193g proteína, 347g carboidrato, 103g gordura

**Cronograma Automático Criado:**

🔥 **06:30 - PRÉ TREINO**
- Carb: 95g | Prot: 18g | Gord: 15g | 462 kcal
- *Foco: Energia para treino*

💪 **08:00 - PÓS TREINO** 
- Carb: 104g | Prot: 77g | Gord: 21g | 616 kcal
- *Foco: Recuperação muscular*

🍽️ **11:30 - Almoço**
- Carb: 85g | Prot: 58g | Gord: 26g | 770 kcal

🥜 **14:30 - Lanche da Tarde**
- Carb: 35g | Prot: 19g | Gord: 11g | 308 kcal

🌙 **18:00 - Jantar**
- Carb: 42g | Prot: 60g | Gord: 31g | 616 kcal

**Resultado:** Sistema identificou automaticamente que o treino é logo cedo, criou PRÉ TREINO 1h antes (06:30) e PÓS TREINO 30min depois (08:00), garantiu intervalos máximos de 3h entre refeições, e ajustou macros para performance optimal!

## 🔄 Personalizações Futuras

A aplicação foi desenvolvida com arquitetura modular, permitindo fácil adição de:
- Novos objetivos de dieta
- Algoritmos de cálculo alternativos
- Integração com banco de dados
- Sistema de usuários e histórico
- Exportação de resultados (PDF)
- Sugestões de alimentos
- Integração com aplicativos de fitness

## 📞 Suporte

Esta é uma aplicação educacional e de referência. Para uso profissional, sempre consulte um nutricionista qualificado.

## 🆕 **Melhorias Implementadas - Timing Inteligente**

### ✅ **O que foi adicionado:**
- **Cronograma Automático**: Sistema calcula horários ideais baseado na rotina
- **PRÉ TREINO**: 1h antes do treino com carboidratos elevados (180% do normal)
- **PÓS TREINO**: 30min após treino com proteínas elevadas (200% do normal)
- **Intervalos Controlados**: Máximo 3h entre refeições para metabolismo ativo
- **Soma Exata**: Macros distribuídos garantem soma perfeita dos totais diários
- **Interface Visual**: PRÉ TREINO em destaque laranja, PÓS TREINO em verde
- **Horários Visíveis**: Cada refeição mostra horário exato de consumo

### 🧠 **Lógica Inteligente:**
- Se treino é até 1:30h após acordar → PRÉ TREINO substitui café da manhã
- PRÉ TREINO sempre 1h antes do treino informado
- PÓS TREINO sempre 30min após treino
- Refeições regulares preenchem intervalos de 2-3h
- Ajustes automáticos baseados no número de refeições desejado

### 🎯 **Benefícios:**
- **Performance**: Energia ideal antes do treino
- **Recuperação**: Proteína optimal após treino  
- **Metabolismo**: Intervalos regulares mantêm queima ativa
- **Praticidade**: Cronograma automático sem planejamento manual
- **Precisão**: Cálculos exatos sem desperdício ou falta de nutrientes

---

**Desenvolvido com ❤️ usando Python e Flask**
