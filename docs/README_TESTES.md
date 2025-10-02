# 📋 Guia de Testes - Distribuição de Refeições

## 🎯 Objetivo
Este guia contém todos os recursos necessários para testar as novas regras de distribuição das refeições implementadas no sistema.

## 📁 Arquivos de Teste Criados

### 1. **CENARIOS_TESTE_REFEICOES.md**
- 📖 Documento principal com cenários detalhados de teste
- 🧪 4 cenários principais + casos limite
- ✅ Checklist completo de validações
- 📊 Dados de teste sugeridos
- 🎯 Critérios de aprovação

### 2. **teste_simples.py**
- 🤖 Script de teste automatizado (sem necessidade de servidor)
- ✅ Valida todos os 4 cenários principais
- 📊 Relatório detalhado de resultados
- 🚀 Execução rápida e fácil

### 3. **dados_teste.json**
- 📋 Dados estruturados para testes manuais
- 👥 8 usuários de teste diferentes
- 📝 Cenários esperados documentados
- 🔍 Validações de macros detalhadas

### 4. **executar_testes.bat**
- 🖥️ Script Windows para executar testes automatizados
- 🔍 Verifica se aplicação está rodando
- 📊 Executa e exibe resultados

## 🚀 Como Executar os Testes

### Teste Automatizado (Recomendado)
```bash
# Opção 1: Script Windows
executar_testes.bat

# Opção 2: Python direto
python teste_simples.py
```

### Teste Manual
1. Execute a aplicação: `python app.py`
2. Acesse: http://localhost:5000
3. Use dados do arquivo `dados_teste.json`
4. Siga validações do `CENARIOS_TESTE_REFEICOES.md`

## ✅ Resultados dos Testes Automatizados

```
🎉 TODOS OS TESTES PASSARAM! Sistema funcionando corretamente.

✅ Testes Aprovados: 4/4
❌ Testes Reprovados: 0/4
```

### Cenários Validados:
- ✅ **Cenário 1**: Treino Cedo (06:00 → 07:30)
- ✅ **Cenário 2**: Treino Tarde (07:00 → 14:00)  
- ✅ **Cenário 3**: Treino Noite (07:00 → 19:00) - SEM CEIA
- ✅ **Cenário Especial**: Acorda 09:00, Treina 14:00 - SEM LANCHE MANHÃ

## 🔍 Regras Implementadas e Validadas

### ✅ Regras Gerais
- Intervalos de 3-4 horas entre refeições
- Sempre incluir pré-treino e pós-treino (exceto Cenário 3)
- Ceia máximo 2h antes de dormir
- Regra especial: acordar após 08:00 sem treino matinal = sem lanche da manhã

### ✅ Cenários Específicos
- **Cenário 1**: Pré-treino logo ao acordar, pós-treino imediato
- **Cenário 2**: Café da manhã normal, pré-treino 1h antes, jantar pós-treino
- **Cenário 3**: SEM CEIA (conforme especificado)
- **Cenário Especial**: SEM lanche da manhã

### ✅ Distribuição de Macros
- **Pré-treino**: Baixa proteína (0.5x), alto carboidrato (1.8x), baixa gordura (0.3x)
- **Pós-treino**: Alta proteína (2.5x), baixo carboidrato (0.8x), gordura moderada (0.6x)
- **Ceia**: Alta proteína (1.5x), baixo carboidrato (0.5x), gordura moderada (1.1x)

## 🎯 Próximos Passos para QA

1. **Executar testes automatizados** para validação rápida
2. **Testar manualmente** com dados reais de usuários
3. **Validar casos limite** (horários exatos: 08:00, 12:00, 18:00)
4. **Testar diferentes números de refeições** (4, 5, 6)
5. **Verificar distribuição de macros** em cada cenário
6. **Testar diferentes objetivos** (cutting, bulking, manutenção)

## 📞 Suporte

Se encontrar problemas ou divergências:
1. Verifique se a aplicação está rodando
2. Execute `python teste_simples.py` para diagnóstico
3. Consulte `CENARIOS_TESTE_REFEICOES.md` para validações detalhadas
4. Use dados do `dados_teste.json` para testes consistentes

---

**Status**: ✅ Sistema funcionando corretamente - Pronto para testes de QA
