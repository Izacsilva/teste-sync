# Tabelas-Verdade

**Disciplina:** Raciocínio Lógico
**Questões:** 5
**Concurso:** Porto Calvo - Agente Comunitário de Saúde

---

## O que são Tabelas-Verdade?

Tabelas-verdade são ferramentas que mostram todos os **possíveis valores lógicos** de uma proposição composta, considerando todas as combinações de valores das proposições simples que a compõe.

**Fundamento:** O número de linhas de uma tabela-verdade é sempre **2ⁿ**, onde n é o número de proposições simples (átomos).

- 1 proposição → 2 linhas (2¹ = 2)
- 2 proposições → 4 linhas (2² = 4)
- 3 proposições → 8 linhas (2³ = 8)
- 4 proposições → 16 linhas (2⁴ = 16)

---

## Tabelas Individuais

### Negação (¬p)

A negação simplesmente inverte o valor.

| p | ¬p |
|---|----|
| V | F |
| F | V |

**Regra:** Se p é verdadeira, ¬p é falsa. Se p é falsa, ¬p é verdadeira.

---

### Conjunção (p ∧ q)

É verdadeira **somente** quando ambas são verdadeiras.

| p | q | p ∧ q |
|---|---|-------|
| V | V | **V** |
| V | F | F |
| F | V | F |
| F | F | F |

**Dica de memorização:** Pense em "E" como um filtro muito rígido — só deixa passar se tudo for verdadeiro.

---

### Disjunção (p ∨ q)

É verdadeira quando **pelo menos uma** é verdadeira.

| p | q | p ∨ q |
|---|---|-------|
| V | V | **V** |
| V | F | **V** |
| F | V | **V** |
| F | F | F |

**Dica:** É falso apenas quando ambas são falsas.

---

### Condicional (p → q)

É falso **somente** quando o antecedente (p) é verdadeiro e o consequente (q) é falso.

| p | q | p → q |
|---|---|-------|
| V | V | **V** |
| V | F | **F** |
| F | V | **V** |
| F | F | **V** |

**Por que assim?**
- "Se chover, então molha" → Se não chove, a frase não pode ser refutada. A预言 falhou apenas se choveu E não molhou.
- p=VERDADEIRO, q=FALSO → mintiu (F)
- p=FALSO → nem chegou a fazer a预言 (V)

---

### Bicondicional (p ↔ q)

É verdadeiro quando ambos têm o **mesmo valor** (ambos V ou ambos F).

| p | q | p ↔ q |
|---|---|-------|
| V | V | **V** |
| V | F | F |
| F | V | F |
| F | F | **V** |

---

## Tabela-Resumo Completa

| p | q | ¬p | p ∧ q | p ∨ q | p → q | p ↔ q |
|---|---|----|-------|-------|-------|-------|
| V | V | F | **V** | **V** | **V** | **V** |
| V | F | F | F | **V** | **F** | F |
| F | V | V | F | **V** | **V** | F |
| F | F | V | F | F | **V** | **V** |

---

## Construindo Tabelas-Verdade: Passo a Passo

### Exemplo: Construir a tabela de ¬(p ∧ q)

**Passo 1:** Identificar o número de proposições = 2 → 2² = 4 linhas

**Passo 2:** Montar a coluna base (todas as combinações)

| p | q |
|---|---|
| V | V |
| V | F |
| F | V |
| F | F |

**Passo 3:** Avaliar p ∧ q

| p | q | p ∧ q |
|---|---|-------|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | F |

**Passo 4:** Aplicar a negação em p ∧ q

| p | q | p ∧ q | ¬(p ∧ q) |
|---|---|-------|----------|
| V | V | V | **F** |
| V | F | F | **V** |
| F | V | F | **V** |
| F | F | F | **V** |

---

### Exemplo: Tabela de (p → q) ∧ r (3 proposições = 2³ = 8 linhas)

| p | q | r | p → q | (p → q) ∧ r |
|---|---|---|-------|-------------|
| V | V | V | V | **V** |
| V | V | F | V | F |
| V | F | V | **F** | **F** |
| V | F | F | **F** | F |
| F | V | V | V | **V** |
| F | V | F | V | F |
| F | F | V | V | **V** |
| F | F | F | V | F |

---

## Tautologia, Contradição e Contingência

### Tautologia
Uma proposição composta é **tautologia** quando é **sempre verdadeira**, independent dos valores das partes.

**Exemplo:** p ∨ ¬p (Princípio do Terceiro Excluído)

| p | ¬p | p ∨ ¬p |
|---|---|--------|
| V | F | **V** |
| F | V | **V** |

Sempre verdadeiro → é TAUTOLOGIA.

---

### Contradição
Uma proposição é **contradição** quando é **sempre falsa**.

**Exemplo:** p ∧ ¬p

| p | ¬p | p ∧ ¬p |
|---|---|--------|
| V | F | F |
| F | V | F |

Sempre falso → é CONTRADIÇÃO.

---

### Contingência
Uma proposição é **contingência** quando pode ser V ou F dependendo dos valores.

A maioria das proposições compostas são contingências.

---

## Técnica para Preencher Tabelas

### Método Binário (para n proposições)

1. Primeira coluna: alterne V/F em blocos de 2ⁿ⁻¹
2. Segunda coluna: alterne em blocos de 2ⁿ⁻²
3. E assim por diante...

**Para 3 proposições (p, q, r) — 8 linhas:**

| p | q | r |
|---|---|---|
| V V V | | |
| V V F | | |
| V F V | | |
| V F F | | |
| F V V | | |
| F V F | | |
| F F V | | |
| F F F | | |

**Regra prática:**
- p: blocos de 4 linhas (2³⁻¹ = 4)
- q: blocos de 2 linhas (2²⁻¹ = 2)
- r: alterna V/F (blocos de 1)

---

## Exemplos Avançados

### Exemplo: Verificar se p → q é equivalente a ¬p ∨ q

Vamos construir as duas tabelas e comparar:

| p | q | p → q | ¬p | ¬p ∨ q |
|---|---|-------|-----|--------|
| V | V | **V** | F | **V** |
| V | F | **F** | F | **F** |
| F | V | **V** | V | **V** |
| F | F | **V** | V | **V** |

**Conclusão:** As colunas de p → q e ¬p ∨ q são **idênticas**! Logo: (p → q) ≡ (¬p ∨ q)

Esta é uma **equivalência lógica** muito importante!

---

### Exemplo: Lei de Morgan — ¬(p ∧ q) ≡ ¬p ∨ ¬q

| p | q | p ∧ q | ¬(p ∧ q) | ¬p | ¬q | ¬p ∨ ¬q |
|---|---|-------|-----------|-----|-----|---------|
| V | V | V | **F** | F | F | **F** |
| V | F | F | **V** | F | V | **V** |
| F | V | F | **V** | V | F | **V** |
| F | F | F | **V** | V | V | **V** |

**Confirmado!** ¬(p ∧ q) ≡ ¬p ∨ ¬q

---

## Dicas para Provas

1. **Conte proposições primeiro:** Use 2ⁿ para saber quantas linhas.
2. **Monte as colunas base primeiro:** Preencha todas as combinações de p, q, r...
3. **Avalie do interior para o exterior:** Resolva os parênteses/operações mais internas primeiro.
4. **Use cores ou marcações:** Na prova, circule ou marque os valores importantes.
5. **Pratique com 3 proposições:** É o mínimo para desafios de equivalência.

---

## Questões de Fixação

**Questão 1:**
Uma tabela-verdade com 3 proposições simples terá quantas linhas?
- a) 6
- b) 8
- c) 9
- d) 16

**Resposta: B** — 2³ = 8 linhas.

---

**Questão 2:**
A proposição "p ∧ ¬p" é uma:
- a) Tautologia
- b) Contradição
- c) Contingência
- d) Implicação

**Resposta: B** — Sempre falsa (contradição).

---

**Questão 3:**
Qual é o valor de (V ∧ F) → (V ∨ F)?
- a) V
- b) F
- c) Indeterminado
- d) Contraditório

**Resposta: A** — V ∧ F = F; V ∨ F = V; F → V = V (premissa falsa torna o condicional verdadeiro).

---

**Questão 4:**
Considere p: "O ACS foi capacitado", q: "O ACS aplica vacinas". Quantas linhas terá a tabela-verdade de p ∧ q?
- a) 2
- b) 4
- c) 8
- d) 16

**Resposta: B** — 2 proposições → 2² = 4 linhas.

---

**Questão 5:**
Complete a tabela para p → q:

| p | q | p → q |
|---|---|-------|
| ? | V | ? |
| F | ? | V |

As respostas corretas são:
- a) F, F, V
- b) V, F, F
- c) V, F, V
- d) F, F, F

**Resposta: C** — Linha 1: p=V, q=F, p→q=F. Linha 2: p=F, q=V, p→q=V.

---

## Resumo Visual

```
TABELA-VERDADE DE 2 PROPOSIÇÕES (4 linhas)

     p     q     ∧     ∨     →     ↔
   ┌───┬───┬─────┬─────┬─────┬─────┐
 1 │ V │ V │  V  │  V  │  V  │  V  │
   ├───┼───┼─────┼─────┼─────┼─────┤
 2 │ V │ F │  F  │  V  │  F  │  F  │
   ├───┼───┼─────┼─────┼─────┼─────┤
 3 │ F │ V │  F  │  V  │  V  │  F  │
   ├───┼───┼─────┼─────┼─────┼─────┤
 4 │ F │ F │  F  │  F  │  V  │  V  │
   └───┴───┴─────┴─────┴─────┴─────┘
```

---

## Referências

**Fonte:** Raciocínio Lógico para Concursos - Teoria e Exercícios (adaptado)