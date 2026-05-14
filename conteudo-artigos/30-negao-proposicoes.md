# Negação de Proposições

**Disciplina:** Raciocínio Lógico
**Questões:** 5
**Concurso:** Porto Calvo - Agente Comunitário de Saúde

---

## Introdução

Negar uma proposição é transformar uma afirmação em sua **contraditória**. Uma negação bem feita deve inverter completamente o valor de verdade: se a original é verdadeira, a negação deve ser falsa, e vice-versa.

**Símbolo:** ¬p (lê-se "não p")

---

## Regras Fundamentais

### Regra da Dupla Negação
¬(¬p) ≡ p

**Exemplo:**
- Original: "O ACS trabalha no território"
- Negação: "Não é verdade que o ACS trabalha no território"
- Equivalent a: "O ACS NÃO trabalha no território"

---

## Negando Proposições Simples

### Afirmações simples

| Original | Negação |
|----------|---------|
| "O paciente está com febre" | "O paciente NÃO está com febre" |
| "A família foi cadastrada" | "A família NÃO foi cadastrada" |

### Usando "não é verdade que"

Qualquer proposição pode ser negada prefixando "Não é verdade que...":

- Original: "O ACS conhece todos os moradores"
- Negação: "Não é verdade que o ACS conhece todos os moradores"

---

## Negando Proposições Compostas

### 1. Negando a Conjunção (p ∧ q)

**Fórmula:** ¬(p ∧ q) ≡ ¬p ∨ ¬q

**Regra:** Para negar "E", troque por "OU" e negue cada parte.

**Exemplo:**
- Original: "O paciente tem dor E tem febre"
- Negação: "O paciente NÃO tem dor OU NÃO tem febre"

**Tradução verbal:**
- "Não é verdade que p e q" ≡ "Não p ou não q"

---

### 2. Negando a Disjunção (p ∨ q)

**Fórmula:** ¬(p ∨ q) ≡ ¬p ∧ ¬q

**Regra:** Para negar "OU", troque por "E" e negue cada parte.

**Exemplo:**
- Original: "O ACS é enfermeiro OU é técnico"
- Negação: "O ACS NÃO é enfermeiro E NÃO é técnico"

**Tradução verbal:**
- "Não é verdade que p ou q" ≡ "Nem p nem q"

---

### 3. Negando o Condicional (p → q)

**Fórmula:** ¬(p → q) ≡ p ∧ ¬q

**Regra:** Mantenha o antecedente (p) E negue o consequente.

**Exemplo:**
- Original: "Se chover, então fico em casa"
- Negação: "Choveu E eu NÃO fiquei em casa"

**Interpretação:** A única forma de "mentir" sobre um condicional é se a promessa foi cumprida mas o resultado não veio.

**Mais exemplos:**
| Original | Negação |
|----------|---------|
| "Se estudo, então passo" | "Estudei E não passei" |
| "Se é brasileiro, então é cidadão" | "É brasileiro E não é cidadão" |
| "Se cadastra, então atualiza" | "Cadastrou E não atualizou" |

---

### 4. Negando o Bicondicional (p ↔ q)

**Fórmula:** ¬(p ↔ q) ≡ (p ∧ ¬q) ∨ (¬p ∧ q)

**Regra:** O bicondicional é falso quando os valores são diferentes.

**Exemplo:**
- Original: "Vou ao posto se e somente se estou doente"
- Negação: "Fui ao posto E não estava doente, OU não fui ao posto E estava doente"

**Simplificando:** "Os valores de p e q são diferentes."

---

## Negando Quantificadores

### "Todo" (∀)

| Tipo | Afirmação | Negação |
|------|-----------|---------|
| Universal Afirmativa | "Todo A é B" | "Algum A NÃO é B" |
| Universal Negativa | "Nenhum A é B" | "Algum A é B" |

**Exemplo:**
- Original: "Todo morador foi visitado"
- Negação: "Algum morador NÃO foi visitado"

---

### "Algum" (∃)

| Tipo | Afirmação | Negação |
|------|-----------|---------|
| Particular Afirmativa | "Algum A é B" | "Nenhum A é B" |
| Particular Negativa | "Algum A NÃO é B" | "Todo A é B" |

**Exemplo:**
- Original: "Algum ACS trabalha à noite"
- Negação: "Nenhum ACS trabalha à noite"

---

### Resumo dos Quantificadores

```
TODO ↔ ALGUM NÃO
ALGUM ↔ NENHUM
NENHUM ↔ ALGUM
```

| Original | Negação |
|----------|---------|
| Todo A é B | Algum A não é B |
| Nenhum A é B | Algum A é B |
| Algum A é B | Nenhum A é B |
| Algum A não é B | Todo A é B |

---

## Negando Proposições com "Apenas"

**"Apenas os agentes de saúde aplicam vacina."**

Estrutura lógica: "Se aplica vacina, então é agente de saúde"
→ Ou equivalentemente: "Apenas agentes de saúde aplicam vacina"

Negação: "Existe alguém que aplica vacina E não é agente de saúde"

**Tradução para lógica:**
- p: "aplica vacina"
- q: "é agente de saúde"
- Original: p → q
- Negação: p ∧ ¬q

---

## Casos Especiais

### Negando "Ou...ou..." (ou exclusivo)

A expressão "Ou A ou B" (mutuamente exclusivo) significa: (A ∨ B) ∧ ¬(A ∧ B)

Negação: "Ou não A ou não B, mas não os dois" = (¬A ∨ ¬B) ∧ (A ∧ B)

Simplificando: (A ∧ B) ∨ (¬A ∧ ¬B) — "ou ambos ou nenhum"

---

### Negando "É necessário que" / "É suficiente que"

- "p é necessário para q" ≡ q → p
- "p é suficiente para q" ≡ p → q

**Exemplo:**
- "Ter diploma é necessário para ser enfermeiro"
- Lógica: Ser enfermeiro → Ter diploma
- Negação: É enfermeiro E não tem diploma

---

## Passo a Passo para Negar

### Método:

1. **Identifique o conectivo principal** da proposição
2. **Aplique a negação** seguindo a tabela abaixo:

| Conectivo | Forma | Negação |
|-----------|-------|---------|
| p ∧ q | conjunção | ¬p ∨ ¬q |
| p ∨ q | disjunção | ¬p ∧ ¬q |
| p → q | condicional | p ∧ ¬q |
| p ↔ q | bicondicional | (p ∧ ¬q) ∨ (¬p ∧ q) |
| ∀x | todo | ∃x ¬ |
| ∃x | algum | ∀x ¬ |

3. **Simplifique** se necessário (use equivalências)

---

## Exemplos Resolvidos

### Exemplo 1: Negação com condicional

**"Se o paciente apresenta sintomas, então é orientado a ficar em casa."**

- p: "paciente apresenta sintomas"
- q: "é orientado a ficar em casa"
- Forma: p → q
- Negação: p ∧ ¬q

**Resultado:** "O paciente apresenta sintomas E NÃO é orientado a ficar em casa."

---

### Exemplo 2: Negação com conjunção

**"O ACS cadastra famílias E atualiza prontuários."**

- p: "ACS cadastra famílias"
- q: "ACS atualiza prontuários"
- Forma: p ∧ q
- Negação: ¬p ∨ ¬q

**Resultado:** "O ACS NÃO cadastra famílias OU NÃO atualiza prontuários."

---

### Exemplo 3: Negação com quantificador

**"Todos os moradores do território foram visitados."**

- Forma: ∀x Visitado(x)
- Negação: ∃x ¬Visitado(x)

**Resultado:** "Existe pelo menos um morador do território que NÃO foi visitado."

---

### Exemplo 4: Negação complexa

**"Se o agente é capacitado E tem experiência, então atende bem a comunidade."**

- p: "agente é capacitado"
- q: "agente tem experiência"
- r: "atende bem a comunidade"
- Forma: (p ∧ q) → r
- Negação: (p ∧ q) ∧ ¬r

**Resultado:** "O agente é capacitado E tem experiência E NÃO atende bem a comunidade."

---

## Dicas para Provas

1. **Condicional é a armadilha:** Lembre-se: negar p → q resulta em p ∧ ¬q, nunca ¬p → ¬q.
2. **Troque conectivos:** "E" vira "OU" e vice-versa na negação.
3. **Quantificadores invertem:** TODO ↔ ALGUM NÃO; NENHUM ↔ ALGUM.
4. **Mantenha o escopo:** Use parênteses para não perder escopo.
5. **Leia em voz alta:** Ao terminar, leia a negação e verifique se faz sentido oposto.

---

## Questões de Fixação

**Questão 1:**
A negação de "O paciente tem dor E tem febre" é:
- a) "O paciente não tem dor E não tem febre"
- b) "O paciente não tem dor OU não tem febre"
- c) "O paciente não tem dor E tem febre"
- d) "O paciente tem dor ou não tem febre"

**Resposta: B** — ¬(p ∧ q) ≡ ¬p ∨ ¬q

---

**Questão 2:**
Qual é a negação de "Se há risco, então acionamos o protocolo"?
- a) "Se não há risco, então não acionamos"
- b) "Há risco E não acionamos o protocolo"
- c) "Não há risco E acionamos o protocolo"
- d) "Há risco OU não acionamos"

**Resposta: B** — ¬(p → q) ≡ p ∧ ¬q

---

**Questão 3:**
A negação de "Todo ACS conhece o território" é:
- a) "Nenhum ACS conhece o território"
- b) "Todo ACS não conhece o território"
- c) "Algum ACS não conhece o território"
- d) "Nenhum ACS não conhece o território"

**Resposta: C** — ¬∀x ≡ ∃x ¬

---

**Questão 4:**
Qual é a forma correta de negar p ∨ q?
- a) ¬p ∨ ¬q
- b) ¬p ∧ ¬q
- c) p ∧ ¬q
- d) ¬p → ¬q

**Resposta: B** — ¬(p ∨ q) ≡ ¬p ∧ ¬q

---

**Questão 5:**
(Adaptada) A negação de "O ACS é enfermeiro ou técnico" é:
- a) "O ACS não é enfermeiro e não é técnico"
- b) "O ACS é enfermeiro e não é técnico"
- c) "O ACS não é enfermeiro ou é técnico"
- d) "O ACS não é enfermeiro e é técnico"

**Resposta: A** — ¬(p ∨ q) ≡ ¬p ∧ ¬q

---

## Tabela Resumo de Negações

| Proposição | Negação |
|------------|---------|
| p ∧ q | ¬p ∨ ¬q |
| p ∨ q | ¬p ∧ ¬q |
| p → q | p ∧ ¬q |
| p ↔ q | (p ∧ ¬q) ∨ (¬p ∧ q) |
| ∀x P(x) | ∃x ¬P(x) |
| ∃x P(x) | ∀x ¬P(x) |
| Todo A é B | Algum A não é B |
| Nenhum A é B | Algum A é B |
| Algum A é B | Nenhum A é B |
| Algum A não é B | Todo A é B |

---

## Referências

**Fonte:** Raciocínio Lógico para Concursos - Teoria e Exercícios (adaptado)