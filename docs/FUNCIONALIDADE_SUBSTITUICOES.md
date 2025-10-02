# 🔄 Funcionalidade de Substituição de Alimentos

## Visão Geral

A funcionalidade de substituição de alimentos permite que os usuários encontrem alternativas nutricionais para alimentos específicos, baseadas em macros similares. Por exemplo, se você tem 100g de frango grelhado no almoço mas não quer comer frango, o sistema pode sugerir 90g de patinho magro como substituição equivalente.

## 🎯 Funcionalidades Implementadas

### Para Usuários Finais
- **Visualizar Substituições**: Cada alimento na biblioteca possui um botão "🔄 Substituições"
- **Calcular Equivalências**: Sistema calcula automaticamente a quantidade equivalente do alimento substituto
- **Macros Equivalentes**: Mostra os valores nutricionais equivalentes para a substituição
- **Interface Intuitiva**: Modal com interface limpa e fácil de usar

### Para Administradores
- **Gerenciar Substituições**: Interface completa para adicionar/remover substituições
- **Buscar Alimentos Similares**: Sistema inteligente que encontra alimentos com macros similares
- **Configurar Ratios**: Definir a proporção entre alimentos (ex: 0.9 significa que 90g do substituto equivalem a 100g do original)
- **Descrições Personalizadas**: Adicionar descrições explicativas para cada substituição

## 🏗️ Arquitetura

### Backend
- **`FoodSubstitutionService`**: Serviço principal que gerencia todas as operações de substituição
- **`food_substitutions.json`**: Arquivo de configuração que armazena as substituições
- **Endpoints da API**: Rotas RESTful para todas as operações

### Frontend
- **Interface Admin**: Página dedicada para gerenciar substituições (`/admin-substitutions`)
- **Interface Usuário**: Modal integrado na biblioteca de alimentos
- **Responsivo**: Funciona perfeitamente em dispositivos móveis

## 📁 Arquivos Criados/Modificados

### Novos Arquivos
- `services/food_substitution_service.py` - Serviço principal
- `food_substitutions.json` - Configuração das substituições
- `templates/admin_substitutions.html` - Interface administrativa
- `test_substitution_functionality.py` - Testes da funcionalidade

### Arquivos Modificados
- `routes/api.py` - Novos endpoints da API
- `routes/admin.py` - Nova rota administrativa
- `templates/admin_menu.html` - Card para gerenciar substituições
- `templates/food_library.html` - Botões e modal de substituições
- `services/__init__.py` - Importação do novo serviço

## 🚀 Como Usar

### Para Usuários
1. Acesse a **Biblioteca de Alimentos**
2. Clique no botão **"🔄 Substituições"** em qualquer alimento
3. Ajuste a quantidade atual se necessário
4. Veja as substituições disponíveis com quantidades equivalentes
5. Use as informações para fazer suas substituições

### Para Administradores
1. Faça login como admin
2. Acesse **"🔄 Substituições de Alimentos"** no menu administrativo
3. **Gerenciar Substituições**:
   - Selecione alimento original e substituto
   - Defina o ratio (proporção)
   - Adicione descrição opcional
   - Clique em "Adicionar Substituição"
4. **Encontrar Similares**:
   - Selecione um alimento
   - Ajuste a tolerância de similaridade
   - Veja sugestões automáticas
   - Clique em um alimento similar para adicionar como substituição

## 🔧 API Endpoints

### Públicos
- `GET /api/food-substitutions/<food_name>` - Buscar substituições de um alimento
- `GET /api/food-substitutions/all` - Listar todas as substituições
- `POST /api/food-substitutions/calculate` - Calcular equivalência
- `POST /api/food-substitutions/similar` - Encontrar alimentos similares

### Administrativos (requer autenticação)
- `POST /api/admin/food-substitutions` - Adicionar substituição
- `DELETE /api/admin/food-substitutions` - Remover substituição

## 📊 Exemplo de Uso

### Cenário: Substituir Frango Grelhado
```
Alimento Original: Frango Grelhado (100g)
- Calorias: 165kcal
- Proteínas: 31g
- Carboidratos: 0g
- Gorduras: 3.6g

Substituições Disponíveis:
1. Patinho Magro (90g)
   - Calorias: 162kcal
   - Proteínas: 23.4g
   - Carboidratos: 0g
   - Gorduras: 7.2g
   - Ratio: 0.9

2. Peito de Frango (100g)
   - Calorias: 150kcal
   - Proteínas: 32g
   - Carboidratos: 0g
   - Gorduras: 2g
   - Ratio: 1.0
```

## 🧪 Testes

Execute o arquivo de teste para verificar a funcionalidade:

```bash
python test_substitution_functionality.py
```

O teste verifica:
- ✅ Adição de substituições
- ✅ Busca de substituições
- ✅ Cálculo de equivalências
- ✅ Busca de alimentos similares
- ✅ Remoção de substituições

## 🔮 Funcionalidades Futuras

- **Substituições por Categoria**: Agrupar por tipo de alimento (proteínas, carboidratos, etc.)
- **Histórico de Substituições**: Rastrear substituições mais utilizadas
- **Sugestões Inteligentes**: IA para sugerir substituições baseadas em preferências
- **Exportar Substituições**: Backup e restauração de configurações
- **Validação Nutricional**: Verificar se as substituições mantêm o equilíbrio nutricional

## 🎨 Interface

### Cores e Estilo
- **Cor Principal**: Gradiente laranja (`#ffecd2` → `#fcb69f`)
- **Ícone**: 🔄 (setas circulares)
- **Design**: Consistente com o resto da aplicação
- **Responsivo**: Adapta-se a diferentes tamanhos de tela

### Elementos Visuais
- **Cards de Substituição**: Bordas coloridas e hover effects
- **Ratios**: Badges coloridos para destacar proporções
- **Macros**: Formatação clara e legível
- **Loading States**: Indicadores de carregamento

## 📝 Notas Técnicas

- **Persistência**: Substituições são salvas em JSON para simplicidade
- **Validação**: Verificação de existência dos alimentos antes de criar substituições
- **Performance**: Cálculos em tempo real via API
- **Segurança**: Endpoints administrativos protegidos por autenticação
- **Escalabilidade**: Estrutura preparada para expansão futura

---

**Desenvolvido com ❤️ para facilitar a vida de quem busca uma alimentação equilibrada e flexível!**
