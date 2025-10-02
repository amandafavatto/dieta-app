# Cenários de Teste - Distribuição de Refeições

## Objetivo
Testar as novas regras de distribuição das refeições baseadas nos cenários específicos implementados.

## Regras Gerais a Validar
- ✅ As refeições devem ter intervalo de 3-4 horas entre elas
- ✅ Sempre incluir pré-treino e pós-treino (exceto Cenário 3)
- ✅ Ceia deve ser no máximo 2h antes de dormir
- ✅ Regra especial: acordar após 08:00 sem treino matinal = sem lanche da manhã

---

## CENÁRIO 1: Treino Cedo (até 2h depois de acordar)

### Teste 1.1: Acorda 06:00, Treina 07:30
**Dados de Entrada:**
- Horário acordar: 06:00
- Horário treino: 07:30
- Número refeições: 6

**Resultado Esperado:**
1. ☀️ Pré-treino - 06:00 (Logo ao acordar)
2. 🥤 Pós-treino - 08:00 (Imediato após treino)
3. 🍽️ Almoço - 12:30
4. 🥤 Lanche da tarde - 15:30 (3h após almoço)
5. 🌙 Jantar - 19:00 (3.5h após lanche)
6. 🌃 Ceia - 21:00 (2h antes de dormir)

**Validações:**
- [ ] Primeira refeição é pré-treino no horário de acordar
- [ ] Segunda refeição é pós-treino 30min após treino
- [ ] Intervalos de 3-4h entre refeições regulares
- [ ] Pós-treino tem alta proteína, baixo carboidrato
- [ ] Pré-treino tem baixa proteína, alto carboidrato

### Teste 1.2: Acorda 07:00, Treina 08:30
**Dados de Entrada:**
- Horário acordar: 07:00
- Horário treino: 08:30
- Número refeições: 5

**Resultado Esperado:**
1. ☀️ Pré-treino - 07:00
2. 🥤 Pós-treino - 09:00
3. 🍽️ Almoço - 12:30
4. 🥤 Lanche da tarde - 15:30
5. 🌙 Jantar - 19:00

**Validações:**
- [ ] Cenário 1 detectado corretamente
- [ ] Sem ceia quando num_refeicoes = 5
- [ ] Intervalos respeitados

---

## CENÁRIO 2: Treino Tarde (entre 12h e 18h)

### Teste 2.1: Acorda 07:00, Treina 14:00
**Dados de Entrada:**
- Horário acordar: 07:00
- Horário treino: 14:00
- Número refeições: 6

**Resultado Esperado:**
1. ☀️ Café da manhã - 07:00
2. 🥪 Lanche da manhã - 10:00 (3h após café)
3. 🍽️ Almoço - 12:30 (5.5h após acordar)
4. ⚡ Pré-treino - 13:00 (1h antes do treino)
5. 🌙 Jantar - 14:30 (Pós treino)
6. 🌃 Ceia - 21:00

**Validações:**
- [ ] Primeira refeição é café da manhã normal
- [ ] Pré-treino 1h antes do treino
- [ ] Jantar é pós-treino (19:30)
- [ ] Intervalos de 3h entre refeições regulares

### Teste 2.2: Acorda 08:00, Treina 16:00
**Dados de Entrada:**
- Horário acordar: 08:00
- Horário treino: 16:00
- Número refeições: 5

**Resultado Esperado:**
1. ☀️ Café da manhã - 08:00
2. 🥪 Lanche da manhã - 11:00
3. 🍽️ Almoço - 13:30
4. ⚡ Pré-treino - 15:00
5. 🌙 Jantar - 16:30

**Validações:**
- [ ] Cenário 2 detectado
- [ ] Sem ceia quando num_refeicoes = 5
- [ ] Pré-treino com timing correto

---

## CENÁRIO 3: Treino à Noite (após 18h) - SEM CEIA

### Teste 3.1: Acorda 07:00, Treina 19:00
**Dados de Entrada:**
- Horário acordar: 07:00
- Horário treino: 19:00
- Número refeições: 6

**Resultado Esperado:**
1. ☀️ Café da manhã - 07:00
2. 🥪 Lanche da manhã - 10:00
3. 🍽️ Almoço - 12:30
4. 🥤 Lanche da tarde - 15:30
5. ⚡ Pré-treino - 18:00 (1h antes do treino)
6. 🌙 Jantar - 19:30 (Pós treino)

**Validações:**
- [ ] Cenário 3 detectado
- [ ] SEM CEIA (conforme regra)
- [ ] Jantar é pós-treino (19:30)
- [ ] Intervalos respeitados

### Teste 3.2: Acorda 08:00, Treina 20:30
**Dados de Entrada:**
- Horário acordar: 08:00
- Horário treino: 20:30
- Número refeições: 5

**Resultado Esperado:**
1. ☀️ Café da manhã - 08:00
2. 🥪 Lanche da manhã - 11:00
3. 🍽️ Almoço - 12:30
4. ⚡ Pré-treino - 19:30
5. 🌙 Jantar - 21:00

**Validações:**
- [ ] Sem ceia mesmo com 5 refeições
- [ ] Pré-treino 1h antes
- [ ] Jantar pós-treino

---

## CENÁRIO ESPECIAL: Acorda após 08:00 sem treino matinal

### Teste 4.1: Acorda 09:00, Treina 14:00
**Dados de Entrada:**
- Horário acordar: 09:00
- Horário treino: 14:00
- Número refeições: 6

**Resultado Esperado:**
1. ☀️ Café da manhã - 09:00
2. 🍽️ Almoço - 12:30 (3.5h após café) - SEM lanche da manhã
3. 🥤 Lanche da tarde - 15:30 (3h após almoço)
4. ⚡ Pré-treino - 13:00 (1h antes do treino)
5. 🌙 Jantar - 14:30 (Pós treino)
6. 🌃 Ceia - 21:00

**Validações:**
- [ ] Cenário especial detectado
- [ ] SEM lanche da manhã (regra especial)
- [ ] Almoço direto após café da manhã
- [ ] Intervalos respeitados

### Teste 4.2: Acorda 10:30, Treina 16:00
**Dados de Entrada:**
- Horário acordar: 10:30
- Horário treino: 16:00
- Número refeições: 5

**Resultado Esperado:**
1. ☀️ Café da manhã - 10:30
2. 🍽️ Almoço - 14:00 (3.5h após café)
3. ⚡ Pré-treino - 15:00 (1h antes do treino)
4. 🌙 Jantar - 16:30 (Pós treino)
5. 🌃 Ceia - 21:00

**Validações:**
- [ ] Sem lanche da manhã
- [ ] Almoço direto após café
- [ ] Cenário especial aplicado

---

## TESTES DE VALIDAÇÃO DE MACROS

### Teste Macro 1: Pós-treino Cenário 1
**Validações:**
- [ ] Proteína alta (2.5x o normal)
- [ ] Carboidrato baixo (0.8x o normal)
- [ ] Gordura moderada (0.6x o normal)
- [ ] Calorias: 20% do total diário

### Teste Macro 2: Pré-treino Todos Cenários
**Validações:**
- [ ] Proteína baixa (0.5x o normal)
- [ ] Carboidrato alto (1.8x o normal)
- [ ] Gordura baixa (0.3x o normal)
- [ ] Calorias: 15% do total diário

### Teste Macro 3: Ceia
**Validações:**
- [ ] Proteína alta (1.5x o normal)
- [ ] Carboidrato baixo (0.5x o normal)
- [ ] Gordura moderada (1.1x o normal)
- [ ] Calorias: 15% do total diário

---

## TESTES DE CASOS LIMITE

### Teste Limite 1: Treino exatamente às 12:00
**Dados:**
- Acordar: 07:00
- Treino: 12:00
- Refeições: 6

**Validação:**
- [ ] Deve ser Cenário 2 (treino tarde)

### Teste Limite 2: Treino exatamente às 18:00
**Dados:**
- Acordar: 07:00
- Treino: 18:00
- Refeições: 6

**Validação:**
- [ ] Deve ser Cenário 3 (treino noite)
- [ ] SEM CEIA

### Teste Limite 3: Acordar exatamente às 08:00
**Dados:**
- Acordar: 08:00
- Treino: 14:00
- Refeições: 6

**Validação:**
- [ ] Deve ser Cenário 2 (não especial)
- [ ] COM lanche da manhã

### Teste Limite 4: Acordar às 08:01
**Dados:**
- Acordar: 08:01
- Treino: 14:00
- Refeições: 6

**Validação:**
- [ ] Deve ser Cenário Especial
- [ ] SEM lanche da manhã

---

## TESTES DE INTEGRAÇÃO

### Teste Integração 1: Diferentes Números de Refeições
**Cenário:** Acordar 07:00, Treinar 14:00
- [ ] 4 refeições: Café, Almoço, Pré-treino, Jantar
- [ ] 5 refeições: Café, Lanche manhã, Almoço, Pré-treino, Jantar
- [ ] 6 refeições: Café, Lanche manhã, Almoço, Pré-treino, Jantar, Ceia

### Teste Integração 2: Diferentes Objetivos
**Cenário:** Mesmo horário, diferentes objetivos
- [ ] Cutting: Distribuição correta de macros
- [ ] Bulking: Distribuição correta de macros
- [ ] Manutenção: Distribuição correta de macros

---

## CHECKLIST DE VALIDAÇÃO GERAL

### Funcionalidades Básicas
- [ ] Aplicação inicia sem erros
- [ ] Formulário aceita todos os campos obrigatórios
- [ ] Cálculo de macros funciona corretamente
- [ ] Distribuição de refeições é gerada

### Regras de Negócio
- [ ] Cenários são detectados corretamente
- [ ] Intervalos de 3-4h entre refeições
- [ ] Pré-treino sempre 1h antes do treino
- [ ] Pós-treino sempre 30min após treino
- [ ] Ceia máximo 2h antes de dormir
- [ ] Cenário 3 SEM ceia
- [ ] Cenário especial SEM lanche da manhã

### Interface
- [ ] Horários exibidos corretamente
- [ ] Títulos e subtítulos das refeições corretos
- [ ] Macros calculados e exibidos
- [ ] Emojis e formatação corretos

### Performance
- [ ] Resposta rápida (< 2 segundos)
- [ ] Sem erros de memória
- [ ] Cálculos precisos

---

## DADOS DE TESTE SUGERIDOS

### Usuário Teste 1 (Cutting)
- Nome: João Silva
- Email: joao@teste.com
- Sexo: Masculino
- Idade: 30
- Altura: 180 cm
- Peso: 80 kg
- Nível atividade: Moderado
- Objetivo: Cutting
- Número refeições: 6
- Horário acordar: 07:00
- Horário treino: 14:00

### Usuário Teste 2 (Bulking)
- Nome: Maria Santos
- Email: maria@teste.com
- Sexo: Feminino
- Idade: 25
- Altura: 165 cm
- Peso: 60 kg
- Nível atividade: Intenso
- Objetivo: Bulking
- Nível esforço: Alto
- Número refeições: 5
- Horário acordar: 09:00
- Horário treino: 19:00

### Usuário Teste 3 (Manutenção)
- Nome: Pedro Costa
- Email: pedro@teste.com
- Sexo: Masculino
- Idade: 35
- Altura: 175 cm
- Peso: 75 kg
- Nível atividade: Leve
- Objetivo: Manutenção
- Número refeições: 4
- Horário acordar: 08:30
- Horário treino: 16:30

---

## COMO EXECUTAR OS TESTES

1. **Acesse a aplicação:** http://localhost:5000
2. **Preencha o formulário** com os dados de teste
3. **Clique em "Calcular"**
4. **Verifique os resultados** conforme as validações listadas
5. **Documente os resultados** encontrados
6. **Reporte bugs** se houver divergências

---

## CRITÉRIOS DE APROVAÇÃO

✅ **APROVADO:** Todos os cenários funcionam conforme especificado
❌ **REPROVADO:** Qualquer cenário não funciona conforme especificado

**Prioridade Alta:** Cenários 1, 2, 3 e Especial
**Prioridade Média:** Validação de macros
**Prioridade Baixa:** Casos limite e integração
