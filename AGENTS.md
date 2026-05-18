# AGENTS.md - Regras para Gestão do Trello de Estudos

## Regras de Ouro

### 1. NÃO CRIAR CARDS DUPLICADOS
- Antes de criar um novo card, verificar se ele já existe no quadro
- Se o card já existe, MOVER o card existente para a lista desejada
- Nunca criar um novo card com o mesmo nome de um existente

### 2. MOVER, NÃO REESCREVER
- Cards devem ser MOVIDOS entre listas, não recriados
- Para atualizar um card, usar a API de PUT para mover entre listas
- Não deletar e recriar cards

### 3. Listas do Quadro
| Lista | Propósito |
|-------|-----------|
| **Edital Completo** | Todos os 52 cards do edital (origem) |
| **Estudar Esta Semana** | Cards da semana atual |
| **Estudo Hoje** | Cards para hoje |
| **Revisão** | Cards em revisão (24h, 7 dias, 30 dias) |
| **Reforço** | Cards com desempenho < 70% |
| **Simulado** | Cards para simulado |
| **Arquivar** | Cards finalizados ou cancelados |

## Fluxo de Trabalho

### Para adicionar cards na semana:
1. Buscar cards existentes pelo nome no quadro
2. Mover (não criar) para "Estudar Esta Semana"
3. Se card não existe, avisar o usuário

### Para mover para "Estudo Hoje":
1. Buscar card existente
2. Mover de "Estudar Esta Semana" para "Estudo Hoje"

### Ao limpar listas:
1. Mover cards para "Arquivar" (não deletar)
2. Preserva histórico de estudos

## Padrão de Nome dos Cards

Usar os nomes exatos do `trello-estudos-acs.json`:
- `Acentuacao grafica`
- `Concordancia verbal e nominal`
- `Sistema operacional Windows`
- `Logica proposicional`
- `Vigilancia epidemiologica`
- etc.

## Comandos Aceitos

```bash
# Mover cards da semana para "Estudar Esta Semana":
python scripts/move_week_to_study_list.py --week 2

# Mover cards específicos para uma lista:
python scripts/move_cards_to_list.py --list "Estudar Esta Semana" --cards "card1,card2"

# NÃO fazer isso:
python scripts/send_week1_to_trello.py  # CRIA duplicados!
```

## Skill do OpenCode

Uma skill está disponível para facilitar o gerenciamento:

**Invocar:** `/trello semana <N>` - move os cards da semana N para "Estudar Esta Semana"

```bash
# Exemplo de uso via skill:
/trello semana 1    # Move cards da semana 1
/trello semana 2    # Move cards da semana 2
/trello hoje        # Move cards de hoje
/trello mover card1,card2 --para Revisão
```

**Arquivo da skill:** `.config/opencode/superpowers/skills/trello-study/SKILL.md`

## Checklist Antes de Enviar ao Trello

- [ ] Card já existe no quadro?
- [ ] Estou movendo (não criando) um card existente?
- [ ] Não vou criar cards duplicados
- [ ] Preservar cards existentes ao limpar listas

## Scripts Disponíveis

| Script | Uso |
|--------|-----|
| `move_cards_to_list.py` | Move cards existentes para uma lista |
| `send_week1_to_trello.py` | ⚠️ NÃO USAR - cria duplicados |
| `update_trello_card_links.py` | Atualiza links de artigos/vídeos nos cards |

---

**Última atualização:** 18/05/2026