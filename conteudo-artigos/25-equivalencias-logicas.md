# Equivalências Lógicas

**Disciplina:** Raciocínio Lógico
**Questões:** 5
**Concurso:** Porto Calvo - Agente Comunitário de Saúde

---

## O que são Equivalências Lógicas?

Duas proposições são **logicamente equivalentes** (≡) quando possuem a **mesma tabela-verdade**. Isso significa que, para qualquer combinação de valores, ambas resultam sempre no mesmo valor.

**Notação:** P ≡ Q (P é equivalente a Q)

---

## Equivalências Fundamentais

### 1. Dupla Negação (DN)
**¬(¬p) ≡ p**

"Não é verdade que não vou" ≡ "Vou"

**Tabela de verificação:**

| p | ¬p | ¬(¬p) |
|---|---|-------|
| V | F | **V** |
| F | V | **F** |

Ambas as colunas coincidem com p.

---

### 2. Equivalência do Condicional (Condicional ↔ Disjunção)
**p → q ≡ ¬p ∨ q**

Esta é uma das equivalências mais importantes em lógica.

**Prova por tabela-verdade:**

| p | q | p → q | ¬p | ¬p ∨ q |
|---|---|-------|-----|--------|
| V | V | **V** | F | **V** |
| V | F | **F** | F | **F** |
| F | V | **V** | V | **V** |
| F | F | **V** | V | **V** |

✅ Ambas as colunas são idênticas!

**Aplicação prática:**
"Se o paciente tem febre, então ele está doente" é logicamente equivalente a "O paciente não tem febre ou ele está doente."

---

### 3. Contrapositiva
**p → q ≡ ¬q → ¬p**

A contrapositiva é a equivalência mais útil para negações de condicionais.

**Exemplo:**
"Se estou na fila, então espero atendimento."
≡ "Se não estou esperando atendimento, então não estou na fila."

**Tabela de verificação:**

| p | q | p → q | ¬q | ¬p | ¬q → ¬p |
|---|---|-------|-----|-----|---------|
| V | V | V | F | F | **V** |
| V | F | F | V | F | **F** |
| F | V | V | F | V | **V** |
| F | F | V | V | V | **V** |

✅ Colunas coincidem.

---

### 4. Leis de De Morgan

#### Primeira Lei: ¬(p ∧ q) ≡ ¬p ∨ ¬q
"A negação da conjunção é a disjunção das negações."

**Exemplo:**
Não é verdade que "o ACS cadastra E atualiza" ≡ "O ACS não cadastra OU não atualiza"

#### Segunda Lei: ¬(p ∨ q) ≡ ¬p ∧ ¬q
"A negação da disjunção é a conjunção das negações."

**Exemplo:**
Não é verdade que "o paciente tem febre OU dor" ≡ "O paciente não tem febre E não tem dor"

**Prova da 1ª Lei:**

| p | q | p ∧ q | ¬(p ∧ q) | ¬p | ¬q | ¬p ∨ ¬q |
|---|---|-------|-----------|-----|-----|---------|
| V | V | V | **F** | F | F | **F** |
| V | F | F | **V** | F | V | **V** |
| F | V | F | **V** | V | F | **V** |
| F | F | F | **V** | V | V | **V** |

✅ Verificado!

---

### 5. Equivalências com Conjunção e Disjunção

#### Idempotência
- p ∧ p ≡ p
- p ∨ p ≡ p

#### Comutatividade
- p ∧ q ≡ q ∧ p
- p ∨ q ≡ q ∨ p

#### Associatividade
- (p ∧ q) ∧ r ≡ p ∧ (q ∧ r)
- (p ∨ q) ∨ r ≡ p ∨ (q ∨ r)

#### Distributividade
- p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r)
- p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r)

---

### 6. Equivalências Importantes com Tautologia e Contradição

- p ∧ V ≡ p (V = verdade sempre)
- p ∨ V ≡ V
- p ∧ F ≡ F
- p ∨ F ≡ p
- p ∧ ¬p ≡ F (contradição)
- p ∨ ¬p ≡ V (tautologia)

---

### 7. Equivalência do Bicondicional
**p ↔ q ≡ (p → q) ∧ (q → p)**

"Tudo ou nada" (mesmo valor) equivale a "p implica q E q implica p".

---

## Simplificação de Proposições

Use as equivalências para simplificar expressões.

### Exemplo: Simplificar ¬(p → q)

**Passo 1:** Substitua p → q por ¬p ∨ q
¬(¬p ∨ q)

**Passo 2:** Aplique De Morgan
¬(¬p) ∧ ¬q

**Passo 3:** Simplifique dupla negação
**p ∧ ¬q** ← resultado final

**Interpretação:** "Não é verdade que se p então q" ≡ "p e não q"

### Exemplo: Simplificar ¬(p ↔ q)

**Passo 1:** p ↔ q ≡ (p ∧ q) ∨ (¬p ∧ ¬q)
¬[(p ∧ q) ∨ (¬p ∧ ¬q)]

**Passo 2:** Aplique De Morgan
¬(p ∧ q) ∧ ¬(¬p ∧ ¬q)

**Passo 3:** Aplique De Morgan em cada parte
(¬p ∨ ¬q) ∧ (p ∨ q)

**Resultado: (¬p ∨ ¬q) ∧ (p ∨ q)**

---

## Aplicações em Provas

### Negando Condicional (via Equivalência)
O problema pede: "Qual a negação de 'Se chover, então fico em casa'?"

**Método 1:** Usando contrapositiva
"Não é verdade que: se chover, então fico em casa"
≡ "Chove E não fico em casa" (p ∧ ¬q)

**Método 2:** Equivalência direta
¬(p → q) ≡ ¬(¬p ∨ q) ≡ p ∧ ¬q

**Resposta:** "Chove e eu não fico em casa."

---

### Negando Bicondicional
"Qual a negação de 'Vou ao trabalho se e somente se estou cadastrado'?"

**Usando equivalência:**
¬(p ↔ q) ≡ (p ∧ ¬q) ∨ (¬p ∧ q)

**Tradução:** "Vou ao trabalho E não estou cadastrado, OU não vou ao trabalho E estou cadastrado."

---

## Questões de Fixação

**Questão 1:**
A expressão ¬(p ∨ q) é equivalente a:
- a) ¬p ∨ ¬q
- b) ¬p ∧ ¬q
- c) p ∧ ¬q
- d) ¬p ∨ q

**Resposta: B** — Segunda Lei de De Morgan.

---

**Questão 2:**
A contrapositiva de "Se sou ACS, então conheço minha comunidade" é:
- a) "Se conheço minha comunidade, então sou ACS"
- b) "Se não sou ACS, então não conheço minha comunidade"
- c) "Se não conheço minha comunidade, então não sou ACS"
- d) "Sou ACS e não conheço minha comunidade"

**Resposta: C** — ¬q → ¬p. Negando o consequente e invertendo.

---

**Questão 3:**
Simplificando ¬(¬p ∧ q), obtemos:
- a) p ∧ ¬q
- b) p ∨ ¬q
- c) ¬p ∨ ¬q
- d) p ∧ q

**Resposta: B** — ¬(¬p ∧ q) ≡ ¬(¬p) ∨ ¬q ≡ p ∨ ¬q.

---

**Questão 4:**
Qual alternativa é equivalente a p → q?
- a) q → p
- b) ¬p → ¬q
- c) ¬p ∨ q
- d) p ∧ ¬q

**Resposta: C** — Equivalência do condicional.

---

**Questão 5:**
A negação de "O paciente tem febre E está tossindo" é:
- a) "O paciente não tem febre E não está tossindo"
- b) "O paciente não tem febre OU não está tossindo"
- c) "O paciente tem febre OU está tossindo"
- d) "O paciente não tem febre E está tossindo"

**Resposta: B** — ¬(p ∧ q) ≡ ¬p ∨ ¬q.

---

## Tabela de Equivalências

| Original | Equivalente a | Nome |
|----------|---------------|------|
| ¬(¬p) | p | Dupla negação |
| p → q | ¬p ∨ q | Condicional |
| p → q | ¬q → ¬p | Contrapositiva |
| ¬(p ∧ q) | ¬p ∨ ¬q | De Morgan 1 |
| ¬(p ∨ q) | ¬p ∧ ¬q | De Morgan 2 |
| p ↔ q | (p → q) ∧ (q → p) | Bicondicional |
| ¬(p → q) | p ∧ ¬q | Negação do condicional |

---

## Dicas para Provas

1. **Memorize as equivalências principais:** De Morgan e Condicional ↔ Disjunção são suficientes para a maioria das questões.
2. **Use contrapositiva para negações:** Mais rápido que expandir tudo.
3. **Simplifique antes de montar tabela:** Quanto mais simples, menos trabalho.
4. **Verifique o resultado:** Se puder, teste com valores V/F se a equivalência é plausível.
5. **Cuidado com "inverso" vs "contrapositivo":** Inverso (¬p → ¬q) NÃO é equivalente ao original!

---

## Referências

**Fonte:** Raciocínio Lógico para Concursos - Teoria e Exercícios (adaptado)