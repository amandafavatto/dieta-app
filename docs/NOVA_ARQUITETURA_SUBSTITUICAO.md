# Nova Arquitetura do Sistema de Substituição de Alimentos

## Visão Geral

A nova arquitetura simplifica o sistema de substituição, reduzindo complexidade e melhorando a performance.

## Arquitetura Atual vs Nova

### Arquitetura Atual (Problemática)
```
┌─────────────────────────────────────────────────────────────┐
│                    FoodSubstitutionService                  │
│  ┌─────────────────┐ ┌─────────────────┐ ┌──────────────┐  │
│  │   Validação     │ │   Cálculo       │ │   Busca      │  │
│  │   Complexa      │ │   Equivalência  │ │   Similares  │  │
│  └─────────────────┘ └─────────────────┘ └──────────────┘  │
│  ┌─────────────────┐ ┌─────────────────┐ ┌──────────────┐  │
│  │   Cache         │ │   Logging       │ │   Erros      │  │
│  │   Manual        │ │   Desorganizado │ │   Inconsist. │  │
│  └─────────────────┘ └─────────────────┘ └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Nova Arquitetura (Simplificada)
```
┌─────────────────────────────────────────────────────────────┐
│                    SubstitutionManager                      │
│  ┌─────────────────┐ ┌─────────────────┐ ┌──────────────┐  │
│  │   Validator     │ │   Calculator    │ │   Finder     │  │
│  │   (Simples)     │ │   (Preciso)     │ │   (Rápido)   │  │
│  └─────────────────┘ └─────────────────┘ └──────────────┘  │
│  ┌─────────────────┐ ┌─────────────────┐ ┌──────────────┐  │
│  │   Cache         │ │   Logger        │ │   Config     │  │
│  │   (Automático)  │ │   (Estruturado) │ │   (Central)  │  │
│  └─────────────────┘ └─────────────────┘ └──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Componentes da Nova Arquitetura

### 1. SubstitutionManager (Classe Principal)
```python
class SubstitutionManager:
    def __init__(self):
        self.validator = SubstitutionValidator()
        self.calculator = EquivalenceCalculator()
        self.finder = SimilarFoodFinder()
        self.cache = SubstitutionCache()
        self.logger = SubstitutionLogger()
        self.config = SubstitutionConfig()
```

### 2. SubstitutionValidator
- Validação simples e consistente
- Verificação de existência na biblioteca
- Validação de parâmetros de entrada
- Tratamento de erros padronizado

### 3. EquivalenceCalculator
- Cálculo preciso de equivalências
- Múltiplos métodos de cálculo
- Validação de ranges nutricionais
- Score de compatibilidade

### 4. SimilarFoodFinder
- Busca rápida de alimentos similares
- Algoritmo otimizado
- Cache inteligente
- Filtros configuráveis

### 5. SubstitutionCache
- Cache automático de buscas
- Invalidação inteligente
- Performance otimizada
- Gerenciamento de memória

### 6. SubstitutionLogger
- Logging estruturado
- Níveis de log configuráveis
- Rastreamento de operações
- Debug facilitado

### 7. SubstitutionConfig
- Configuração centralizada
- Parâmetros ajustáveis
- Valores padrão
- Validação de configuração

## Fluxo de Operação

### 1. Substituição Configurada
```
Usuário → SubstitutionManager → Validator → Calculator → Resultado
```

### 2. Busca de Similares
```
Usuário → SubstitutionManager → Finder → Cache → Resultado
```

### 3. Validação de Plano
```
Plano → SubstitutionManager → Validator → Calculator → Plano Atualizado
```

## Endpoints da API (Simplificados)

### 1. POST /api/substitution/calculate
- Calcula equivalência entre dois alimentos
- Parâmetros: original_food, substitute_food, quantity
- Retorna: quantidade equivalente e macros

### 2. GET /api/substitution/similar
- Busca alimentos similares
- Parâmetros: food_name, limit, tolerance
- Retorna: lista de alimentos similares

### 3. POST /api/substitution/validate
- Valida uma substituição
- Parâmetros: substitution_data
- Retorna: validação e sugestões

### 4. GET /api/substitution/config
- Obtém configurações
- Retorna: configurações atuais

## Estrutura de Dados

### Substituição
```json
{
  "original": {
    "name": "frango grelhado",
    "quantity": 100,
    "unit": "g"
  },
  "substitute": {
    "name": "tilápia",
    "quantity": 120,
    "unit": "g"
  },
  "ratio": 1.2,
  "compatibility_score": 0.95,
  "macros_difference": {
    "protein": 2.1,
    "carbs": -0.5,
    "fat": -1.2,
    "calories": 8
  }
}
```

### Configuração
```json
{
  "tolerance": {
    "protein": 0.1,
    "carbs": 0.15,
    "fat": 0.2,
    "calories": 0.1
  },
  "cache": {
    "enabled": true,
    "ttl": 3600,
    "max_size": 1000
  },
  "logging": {
    "level": "INFO",
    "file": "logs/substitution.log"
  }
}
```

## Benefícios da Nova Arquitetura

### 1. Simplicidade
- Código mais limpo e organizado
- Responsabilidades bem definidas
- Menos complexidade desnecessária

### 2. Performance
- Cache inteligente
- Algoritmos otimizados
- Menos overhead

### 3. Manutenibilidade
- Código modular
- Testes unitários facilitados
- Debug simplificado

### 4. Extensibilidade
- Fácil adição de novos métodos
- Configuração flexível
- Plugins possíveis

### 5. Confiabilidade
- Validação robusta
- Tratamento de erros consistente
- Logging estruturado

## Plano de Implementação

### Fase 1: Estrutura Base
- [ ] Criar SubstitutionManager
- [ ] Implementar SubstitutionValidator
- [ ] Implementar EquivalenceCalculator
- [ ] Implementar SimilarFoodFinder

### Fase 2: Funcionalidades
- [ ] Implementar SubstitutionCache
- [ ] Implementar SubstitutionLogger
- [ ] Implementar SubstitutionConfig
- [ ] Criar endpoints da API

### Fase 3: Integração
- [ ] Integrar com o plano alimentar
- [ ] Atualizar interface do usuário
- [ ] Migrar dados existentes
- [ ] Testes de integração

### Fase 4: Otimização
- [ ] Otimizar performance
- [ ] Melhorar cache
- [ ] Ajustar configurações
- [ ] Monitoramento

## Migração

### 1. Backup (Concluído)
- [x] Backup dos arquivos existentes
- [x] Documentação da arquitetura atual

### 2. Implementação
- [ ] Criar nova estrutura
- [ ] Implementar componentes
- [ ] Testes unitários
- [ ] Testes de integração

### 3. Deploy
- [ ] Deploy em ambiente de teste
- [ ] Validação funcional
- [ ] Deploy em produção
- [ ] Monitoramento

## Considerações Técnicas

### 1. Compatibilidade
- Manter compatibilidade com dados existentes
- Migração gradual
- Rollback possível

### 2. Performance
- Cache inteligente
- Algoritmos otimizados
- Monitoramento de performance

### 3. Segurança
- Validação de entrada
- Sanitização de dados
- Logs de auditoria

### 4. Escalabilidade
- Arquitetura modular
- Configuração flexível
- Extensibilidade

## Conclusão

A nova arquitetura resolve os problemas identificados no sistema atual:
- Simplifica a complexidade
- Melhora a performance
- Facilita a manutenção
- Aumenta a confiabilidade
- Permite extensibilidade

O redesenho mantém a funcionalidade existente enquanto melhora significativamente a qualidade do código e a experiência do usuário.
