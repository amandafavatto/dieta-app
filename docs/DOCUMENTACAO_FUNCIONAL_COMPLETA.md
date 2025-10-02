# 📋 Documentação Funcional Completa - Calculadora de Macros Nutricionais

## 📖 Visão Geral

A **Calculadora de Macros Nutricionais** é uma aplicação web desenvolvida em Flask que calcula e distribui macronutrientes (proteínas, carboidratos e gorduras) de forma personalizada baseada em dados antropométricos, objetivos e horários do usuário.

### 🎯 Objetivo Principal
Fornecer uma ferramenta educacional para cálculo de macronutrientes que considera:
- Características físicas individuais
- Nível de atividade física
- Objetivos específicos (cutting, bulking, manutenção)
- Cronograma personalizado de refeições baseado em horários

---

## 🏗️ Arquitetura do Sistema

### Tecnologias Utilizadas
- **Backend**: Python 3.x + Flask
- **Frontend**: HTML5 + CSS3 + JavaScript (Vanilla)
- **Cálculos**: Fórmulas científicas validadas (Mifflin-St Jeor)
- **Interface**: Design responsivo com gradientes modernos

### Estrutura de Arquivos
```
ProjetoCursor/
├── app.py                          # Aplicação principal Flask
├── templates/
│   └── index.html                  # Interface web
├── requirements.txt                 # Dependências Python
├── run.bat                        # Script de execução Windows
├── setup.bat                      # Script de configuração
└── venv/                          # Ambiente virtual Python
```

---

## 🔧 Funcionalidades Principais

### 1. **Cálculo de Metabolismo**
- **TMB (Taxa Metabólica Basal)**: Fórmula de Mifflin-St Jeor
- **TDEE (Gasto Energético Total)**: TMB × Fator de Atividade
- **Ajuste por Objetivo**: Déficits/superávits calóricos específicos

### 2. **Distribuição de Macros**
- **Cutting**: Proteína 1.9g/kg, Carboidratos 3g/kg, Gorduras 0.8g/kg
- **Bulking**: Proteína 2g/kg, Gorduras 0.9g/kg, Carboidratos variáveis (4-7g/kg)
- **Manutenção**: Valores intermediários balanceados

### 3. **Cronograma Inteligente de Refeições**
- **Intervalos de 3h30** entre refeições
- **4 Cenários específicos** baseados em horários:
  - Cenário 1: Treino cedo (até 2h após acordar)
  - Cenário 2: Treino tarde (12h-18h)
  - Cenário 3: Treino noturno (após 18h) - SEM CEIA
  - Cenário Especial: Acorda após 08:00 sem treino matinal

### 4. **Validação de Horários**
- Verificação automática do intervalo entre última refeição e horário de dormir
- Alertas para intervalos inadequados (< 2h ou > 4h)

---

## 📊 Algoritmos e Cálculos

### Fórmula de TMB (Mifflin-St Jeor)
```
Masculino: TMB = 10 × peso + 6.25 × altura - 5 × idade + 5
Feminino: TMB = 10 × peso + 6.25 × altura - 5 × idade - 161
```

### Fatores de Atividade
| Nível | Descrição | Fator |
|-------|-----------|-------|
| Sedentário | Sem exercício | 1.2 |
| Leve | 1-3 dias/semana | 1.375 |
| Moderado | 3-5 dias/semana | 1.55 |
| Intenso | 6-7 dias/semana | 1.725 |
| Muito Intenso | 2x/dia | 1.9 |

### Déficits Calóricos por Atividade
| Nível de Atividade | Déficit |
|-------------------|---------|
| Sedentário | 30% |
| Leve | 22% |
| Moderado | 25% |
| Intenso | 30% |
| Muito Intenso | 30% |

---

## 🍽️ Sistema de Distribuição de Refeições

### Tipos de Refeições
1. **☀️ Café da manhã** - 20% das calorias
2. **🥪 Lanche da manhã** - 10% das calorias
3. **🍽️ Almoço** - 25% das calorias
4. **🥤 Lanche da tarde** - 10% das calorias
5. **🌙 Jantar** - 20% das calorias
6. **🌃 Ceia** - 15% das calorias (exceto cenário 3)

### Refeições Especiais
- **⚡ Pré-treino**: 15% das calorias, foco em carboidratos (1.8x)
- **🥤 Pós-treino**: 20% das calorias, foco em proteína (2.5x)

### Fatores de Distribuição por Macro
| Tipo de Refeição | Proteína | Carboidrato | Gordura |
|------------------|----------|-------------|---------|
| Pré-treino | 0.5x | 1.8x | 0.3x |
| Pós-treino | 2.5x | 0.8x | 0.6x |
| Café da manhã | 1.0x | 1.3x | 0.8x |
| Almoço | 1.2x | 1.1x | 1.0x |
| Jantar | 1.3x | 0.7x | 1.2x |
| Lanches | 0.8x | 1.0-1.1x | 0.9-1.0x |
| Ceia | 1.5x | 0.5x | 1.1x |

---

## 🎨 Interface do Usuário

### Formulário de Entrada
- **Dados Pessoais**: Nome, email, sexo, idade, altura, peso
- **Atividade**: Nível de atividade física (5 opções)
- **Objetivo**: Cutting, Bulking ou Manutenção
- **Nível de Esforço**: Campo específico para Bulking (médio/alto)
- **Horários**: Acordar, treino e dormir

### Resultados Exibidos
1. **Resumo Geral**: TMB, TDEE, objetivo e atividade
2. **Macros Totais**: Calorias, proteína, carboidrato e gordura
3. **Distribuição por Refeições**: Cronograma detalhado com horários
4. **Validação de Sono**: Alertas sobre intervalos inadequados

### Características Visuais
- Design responsivo com gradientes modernos
- Cards diferenciados para pré/pós treino
- Modal de aviso sobre uso educacional
- Animações suaves e feedback visual

---

## 🔄 Fluxo de Funcionamento

### 1. **Entrada de Dados**
```
Usuário preenche formulário → Validação frontend → Envio para backend
```

### 2. **Processamento**
```
Recebe dados → Calcula TMB → Calcula TDEE → Ajusta por objetivo → 
Calcula macros → Determina cenário → Gera cronograma → 
Distribui macros → Valida horários → Retorna resultado
```

### 3. **Exibição**
```
Backend retorna JSON → Frontend processa → Exibe resultados → 
Mostra validações → Permite nova calculação
```

---

## 🧪 Cenários de Teste

### Cenário 1: Treino Cedo
- **Acordar**: 06:00
- **Treino**: 07:30
- **Resultado**: Pré-treino às 06:00, pós-treino às 09:30

### Cenário 2: Treino Tarde
- **Acordar**: 07:00
- **Treino**: 14:00
- **Resultado**: Pré-treino às 13:00, pós-treino às 16:00

### Cenário 3: Treino Noturno
- **Acordar**: 08:00
- **Treino**: 19:00
- **Resultado**: Pré-treino às 18:00, pós-treino às 21:00, SEM CEIA

### Cenário Especial: Sem Treino Matinal
- **Acordar**: 09:00
- **Treino**: 15:00
- **Resultado**: Cronograma adaptado para acordar tarde

---

## ⚠️ Validações e Limitações

### Validações Implementadas
- **Idade**: 16-100 anos
- **Altura**: 140-220 cm
- **Peso**: 40-200 kg
- **Horários**: Formato HH:MM válido
- **Intervalo sono**: 2-4h entre última refeição e dormir

### Limitações Conhecidas
- Não considera condições médicas específicas
- Não substitui acompanhamento profissional
- Cálculos baseados em fórmulas gerais
- Não considera preferências alimentares individuais

---

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.x
- Navegador web moderno
- Sistema operacional Windows/Linux/Mac

### Instalação
```bash
# Clone ou baixe o projeto
cd ProjetoCursor

# Execute o script de configuração
setup.bat  # Windows
# ou
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Execução
```bash
# Método 1: Script automatizado
run.bat  # Windows

# Método 2: Manual
venv\Scripts\activate
python app.py
```

### Acesso
- **URL**: http://localhost:5000
- **Porta**: 5000 (configurável)

---

## 📈 Exemplo de Uso

### Entrada de Dados
```
Nome: João Silva
Email: joao@email.com
Sexo: Masculino
Idade: 30 anos
Altura: 180 cm
Peso: 80 kg
Atividade: Moderado
Objetivo: Cutting
Acordar: 07:00
Treino: 18:00
Dormir: 23:00
```

### Resultado Esperado
```
TMB: 1.847 kcal
TDEE: 2.863 kcal
Calorias Totais: 2.147 kcal (déficit de 25%)

Macros:
- Proteína: 152g (1.9g/kg)
- Carboidrato: 240g (3g/kg)
- Gordura: 64g (0.8g/kg)

Refeições:
07:00 - Café da manhã (429 kcal)
10:30 - Lanche da manhã (215 kcal)
14:00 - Almoço (537 kcal)
17:00 - Pré-treino (322 kcal)
20:00 - Pós-treino (429 kcal)
23:00 - Jantar (215 kcal)
```

---

## 🔧 Manutenção e Extensibilidade

### Pontos de Extensão
1. **Novos Objetivos**: Adicionar novos tipos de dieta
2. **Fórmulas Alternativas**: Implementar outras fórmulas de TMB
3. **Personalização**: Permitir ajustes manuais de macros
4. **Histórico**: Salvar cálculos anteriores
5. **Exportação**: PDF ou planilha com resultados

### Melhorias Futuras
- Integração com APIs de alimentos
- Calculadora de receitas
- Acompanhamento de progresso
- Versão mobile nativa
- Sistema de usuários e perfis

---

## 📞 Suporte e Contato

### Para Desenvolvedores
- Código documentado com comentários em português
- Estrutura modular para fácil manutenção
- Testes unitários recomendados para novas funcionalidades

### Para Usuários
- Interface intuitiva e responsiva
- Validações claras e mensagens de erro
- Modal de aviso sobre uso educacional

---

## 📝 Notas Importantes

### Uso Educacional
⚠️ **IMPORTANTE**: Esta ferramenta é educacional e não substitui o acompanhamento de profissionais qualificados em nutrição ou medicina.

### Precisão dos Cálculos
- Baseados em fórmulas científicas validadas
- Consideram variações individuais através de fatores de atividade
- Adaptados para diferentes objetivos e cenários

### Responsabilidade
- Usuário deve consultar profissionais para objetivos específicos
- Não recomendado para pessoas com condições médicas especiais
- Uso sob própria responsabilidade do usuário

---

*Documentação gerada automaticamente - Versão 1.0*
*Última atualização: Dezembro 2024*
