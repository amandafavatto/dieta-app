# 📋 Regras de Negócio Detalhadas - Calculadora de Macros Nutricionais

## 🎯 Visão Geral das Regras

Este documento detalha todas as regras de negócio implementadas no sistema de cálculo de macros nutricionais, organizadas por domínio funcional.

---

## 🧮 REGRAS DE CÁLCULO METABÓLICO

### **RN001: Cálculo de TMB (Taxa Metabólica Basal)**
- **Fórmula**: Mifflin-St Jeor
- **Masculino**: `TMB = 10 × peso + 6.25 × altura - 5 × idade + 5`
- **Feminino**: `TMB = 10 × peso + 6.25 × altura - 5 × idade - 161`
- **Unidades**: peso (kg), altura (cm), idade (anos)
- **Resultado**: kcal/dia

### **RN002: Cálculo de TDEE (Gasto Energético Total)**
- **Fórmula**: `TDEE = TMB × Fator_de_Atividade`
- **Fatores de Atividade**:
  - Sedentário: 1.2
  - Leve: 1.375
  - Moderado: 1.55
  - Intenso: 1.725
  - Muito Intenso: 1.9

### **RN002.1: Cálculo de IMC**
- **Fórmula**: Peso x altura²

### **RN003: Ajuste Calórico por Objetivo**
- **Cutting**: Aplica déficit específico por nível de atividade
- **Bulking**: Superávit fixo de 10%
- **Manutenção**: Mantém TDEE sem ajuste

---

## 🎯 REGRAS DE OBJETIVOS E DÉFICITS

### **RN004: Déficits Calóricos para Cutting**
- **Sedentário**: 30% de déficit
- **Leve**: 22% de déficit
- **Moderado**: 25% de déficit
- **Intenso**: 30% de déficit
- **Muito Intenso**: 30% de déficit

### **RN004.1: Gatilho Sobrepeso**
- **IMC > 25**: -5% ao calculo de déficit

### **RN005: Superávit para Bulking**
- **Valor Fixo**: +10% do TDEE
- **Independente**: Do nível de atividade

### **RN006: Manutenção**
- **Sem Ajuste**: Mantém exatamente o TDEE calculado

---

## 🥗 REGRAS DE DISTRIBUIÇÃO DE MACROS

### **RN007: Macros para Cutting**
- **Proteína**: 1.9g/kg de peso corporal
- **Carboidrato**: 3.0g/kg de peso corporal
- **Gordura**: 0.8g/kg de peso corporal

### **RN008: Macros para Bulking**
- **Proteína**: 2.1g/kg de peso corporal
- **Gordura**: 0.9g/kg de peso corporal
- **Carboidrato**: 
  - Esforço Médio: 4.0g/kg
  - Alto Esforço: 7.0g/kg

### **RN009: Macros para Manutenção**
- **Proteína**: 1,8 g/kg de peso corporal (fixo, prioridade de preservação muscular).
- **Gordura**: 0,85 g/kg de peso corporal (mínimo para suporte hormonal e funções vitais).
- **Carboidrato**: ajustados de acordo com o saldo calórico restante, após a definição de proteína e gordura, correspondendo às calorias disponíveis da meta de manutenção.
- **Fórmula**: Carboidratos(g) = (Calorias Totais − (Proteına kcal + Gordura kcal)​)/4

---

## ⏰ REGRAS DE CRONOGRAMA E TIMING

### **RN010: Intervalos entre Refeições**
- **Padrão**: De 3h a 4h
- **Exceção**: Pré/pós treino seguem timing específico

### **RN011: Timing do Pré-treino**
- **Horário**: 1 hora antes do treino
- **Exceção**: Se treino é ≤ 2h após acordar, pré-treino substitui primeira refeição

### **RN012: Timing do Pós-treino**
- **Horário**: 2,5 horas após o horario de treino
- **Fixo**: Não varia conforme cenário

### **RN013: Determinação de Cenários**
- **Cenário 1**: Treino ≤ 2h após acordar
- **Cenário 2**: Treino entre 12h e 18h
- **Cenário 3**: Treino após 18h
- **Cenário Especial**: Acorda após 08:00 e treino ≥ 12h

---

## 🍽️ REGRAS DE DISTRIBUIÇÃO DE REFEIÇÕES

### **RN014: Cenário 1 - Treino Cedo**
- **Refeições**: Café da manhã, Almoço, Lanche da tarde, Jantar, Ceia
- **Característica**: Pré-treino pode substituir café da manhã

### **RN015: Cenário 2 - Treino Tarde**
- **Refeições**: Café da manhã, Lanche da manhã, Almoço, Jantar, Ceia
- **Característica**: Distribuição equilibrada

### **RN016: Cenário 3 - Treino Noturno**
- **Refeições**: Café da manhã, Lanche da manhã, Almoço, Lanche da tarde, Jantar
- **Regra Especial**: **SEM CEIA** (evita refeição próxima ao sono)

### **RN017: Cenário Especial - Acorda Tarde**
- **Refeições**: Café da manhã, Almoço, Lanche da tarde, Jantar, Ceia
- **Característica**: Adaptado para quem acorda tarde

---

## 🎯 REGRAS DE DISTRIBUIÇÃO PROPORCIONAL

### **RN018: Pesos por Tipo de Refeição**
- **Pré-treino**: Proteína 0.5x, Carboidrato 1.8x, Gordura 0.3x, Calorias 1.0x
- **Pós-treino**: Proteína 2.5x, Carboidrato 0.8x, Gordura 0.6x, Calorias 1.2x
- **Café da manhã**: Proteína 1.0x, Carboidrato 1.3x, Gordura 0.8x, Calorias 1.2x
- **Almoço**: Proteína 1.2x, Carboidrato 1.1x, Gordura 1.0x, Calorias 1.5x
- **Jantar**: Proteína 1.3x, Carboidrato 0.7x, Gordura 1.2x, Calorias 1.2x
- **Lanche da manhã**: Proteína 0.8x, Carboidrato 1.1x, Gordura 0.9x, Calorias 0.8x
- **Lanche da tarde**: Proteína 0.8x, Carboidrato 1.0x, Gordura 1.0x, Calorias 0.8x
- **Ceia**: Proteína 1.5x, Carboidrato 0.5x, Gordura 1.1x, Calorias 1.0x

### **RN019: Cálculo Proporcional**
- **Fórmula**: `Macro_Refeição = (Macro_Total × Peso_Tipo) / Soma_Pesos_Tipo`
- **Aplicado**: Individualmente para cada macronutriente

### **RN020: Ajuste de Arredondamento**
- **Regra**: Diferenças de arredondamento são ajustadas na última refeição
- **Objetivo**: Garantir soma exata dos macros totais

---

## ⚠️ REGRAS DE VALIDAÇÃO

### **RN021: Validação de Horário de Sono**
- **Intervalo Mínimo**: 2 horas entre última refeição e dormir
- **Intervalo Máximo**: 4 horas entre última refeição e dormir
- **Ação**: Gera alerta se fora do intervalo

### **RN022: Validação de Valores Mínimos**
- **Proteína**: Mínimo 1g por refeição
- **Carboidrato**: Mínimo 1g por refeição
- **Gordura**: Mínimo 1g por refeição
- **Calorias**: Mínimo 50kcal por refeição

### **RN023: Validação de Entrada**
- **Idade**: Entre 16 e 100 anos
- **Altura**: Entre 140 e 220 cm
- **Peso**: Entre 40 e 200 kg
- **Horários**: Formato HH:MM válido

---

## 🔄 REGRAS DE PROCESSAMENTO

### **RN024: Ordem de Processamento**
1. Calcular TMB
2. Calcular TDEE
3. Ajustar calorias por objetivo
4. Calcular macros totais
5. Determinar cenário
6. Gerar cronograma
7. Distribuir macros proporcionalmente
8. Validar horário de sono
9. Retornar resultado

### **RN025: Tratamento de Erros**
- **Erro de Cálculo**: Retorna erro 400 com mensagem
- **Dados Inválidos**: Validação frontend antes do envio
- **Exceções**: Capturadas e retornadas como erro genérico

---

## 🎨 REGRAS DE INTERFACE

### **RN026: Exibição de Resultados**
- **TMB**: Arredondado para número inteiro
- **TDEE**: Arredondado para número inteiro
- **Macros**: Arredondados para 1 casa decimal
- **Calorias**: Arredondadas para número inteiro

### **RN027: Formatação de Horários**
- **Formato**: HH:MM (24 horas)
- **Exibição**: Mantém formato original

### **RN028: Campos Condicionais**
- **Nível de Esforço**: Visível apenas quando objetivo = "bulking"
- **Valor Padrão**: "medio" quando não especificado

---

## 🚫 REGRAS DE RESTRIÇÃO

### **RN029: Restrições de Cenário 3**
- **Ceia**: Proibida quando treino é após 18h
- **Motivo**: Evitar refeição próxima ao sono

### **RN030: Restrições de Timing**
- **Pré-treino**: Não pode ser após o treino
- **Pós-treino**: Não pode ser antes do treino
- **Intervalos**: Respeitados mesmo com ajustes de timing

---

## 📊 REGRAS DE ARREDONDAMENTO

### **RN031: Precisão de Cálculos**
- **TMB/TDEE**: Arredondamento para inteiro
- **Macros**: 1 casa decimal
- **Calorias**: Arredondamento para inteiro
- **Horários**: Mantém precisão de minutos

### **RN032: Compensação de Diferenças**
- **Última Refeição**: Recebe diferenças de arredondamento
- **Garantia**: Soma total sempre igual aos macros calculados

---

## 🔧 REGRAS DE CONFIGURAÇÃO

### **RN033: Configurações Padrão**
- **Horário Acordar**: 07:00
- **Horário Treino**: 18:00
- **Horário Dormir**: 23:00
- **Nível Esforço**: "medio"

### **RN034: Configurações de Sistema**
- **JSON Encoding**: UTF-8
- **CORS**: Permitido para todos os origins
- **Debug**: Habilitado em desenvolvimento

---

## 📝 REGRAS DE DOCUMENTAÇÃO

### **RN035: Aviso Educacional**
- **Modal**: Exibido na primeira visita
- **Conteúdo**: Aviso sobre uso educacional
- **Armazenamento**: localStorage para não repetir

### **RN036: Mensagens de Validação**
- **Formato**: Português brasileiro
- **Tom**: Educativo e informativo
- **Detalhamento**: Explica o problema e sugere solução

---

## 🎯 REGRAS DE NEGÓCIO ESPECÍFICAS

### **RN037: Lógica de Treino Muito Cedo**
- **Condição**: Treino ≤ 2h após acordar
- **Ação**: Pré-treino substitui primeira refeição normal
- **Pós-treino**: 2h após o treino

### **RN038: Lógica de Treino Normal**
- **Condição**: Treino > 2h após acordar
- **Ação**: Refeições normais até 1h antes do treino
- **Pré-treino**: 1h antes do treino
- **Pós-treino**: 2h após o treino

### **RN039: Lógica de Cenário Especial**
- **Condição**: Acorda após 08:00 E treino ≥ 12h
- **Ação**: Usa cronograma especial adaptado
- **Característica**: Não é considerado treino matinal

---

## 🔍 REGRAS DE VALIDAÇÃO AVANÇADA

### **RN040: Validação de Cenário**
- **Prioridade**: Cenário especial tem prioridade sobre outros
- **Fallback**: Cenário 3 se nenhum outro se aplica

### **RN041: Validação de Horários Conflitantes**
- **Conflito**: Treino antes de acordar (horário negativo)
- **Tratamento**: Considera como treino do dia seguinte
- **Cálculo**: Adiciona 24h para correção

---

## 📈 REGRAS DE PERFORMANCE

### **RN042: Otimização de Cálculos**
- **Cache**: Fatores de atividade são constantes
- **Precisão**: Cálculos em ponto flutuante
- **Arredondamento**: Aplicado apenas na exibição

### **RN043: Tratamento de Dados**
- **Conversão**: Strings para números com validação
- **Validação**: Tipos de dados antes do processamento
- **Sanitização**: Dados de entrada são limpos

---

## 🎨 REGRAS DE EXPERIÊNCIA DO USUÁRIO

### **RN044: Feedback Visual**
- **Loading**: Exibido durante processamento
- **Estados**: Formulário, Loading, Resultados
- **Transições**: Suaves entre estados

### **RN045: Responsividade**
- **Mobile**: Layout adaptado para telas pequenas
- **Desktop**: Layout otimizado para telas grandes
- **Tablet**: Layout intermediário

---

## 🔒 REGRAS DE SEGURANÇA

### **RN046: Validação de Entrada**
- **Sanitização**: Todos os inputs são validados
- **Tipos**: Verificação de tipos de dados
- **Ranges**: Valores dentro de limites aceitáveis

### **RN047: Tratamento de Erros**
- **Logs**: Erros são capturados e tratados
- **Usuário**: Mensagens de erro amigáveis
- **Sistema**: Não exposição de detalhes técnicos

---

## 📋 RESUMO DAS REGRAS PRINCIPAIS

### **Cálculo Metabólico**
- TMB: Mifflin-St Jeor
- TDEE: TMB × Fator Atividade
- Ajuste: Déficit/Superávit por objetivo

### **Distribuição de Macros**
- Cutting: 1.9g/kg proteína, 3g/kg carboidrato, 0.8g/kg gordura
- Bulking: 2g/kg proteína, 0.9g/kg gordura, 4-7g/kg carboidrato
- Manutenção: Valores intermediários

### **Cronograma de Refeições**
- Intervalos: 3h30 entre refeições
- Cenários: 4 tipos baseados em horários
- Timing: Pré-treino 1h antes, pós-treino 2h depois

### **Validações**
- Horário de sono: 2-4h após última refeição
- Valores mínimos: 1g macros, 50kcal por refeição
- Entrada: Ranges específicos para cada campo

---

*Documento de Regras de Negócio - Versão 1.0*  
*Última atualização: Dezembro 2024*
