# Conectivos Lógicos

**Disciplina:** Raciocínio Lógico
**Questões:** 5
**Concurso:** Porto Calvo - Agente Comunitário de Saúde

---

## O que são Conectivos Lógicos?

Conectivos lógicos são palavras ou símbolos que juntam proposições simples para formar proposições compostas. São a "cola" que conecta ideias no raciocínio lógico.

Os **cinco conectivos fundamentais** são:

| Símbolo | Nome | Palavrachave | Leitura |
|---------|------|--------------|---------|
| ¬ | Negação | "não", "não é verdade que" | Não p |
| ∧ | Conjunção | "e", "mas", "todavia" | p e q |
| ∨ | Disjunção | "ou", "ou...ou" | p ou q |
| → | Condicional | "se...então", "implica" | Se p, então q |
| ↔ | Bicondicional | "...se e somente se..." | p se e somente se q |

---

## 1. Negação (¬)

A negação **inverte** o valor da proposição.

**Regras:**
- Se p é V → ¬p é F
- Se p é F → ¬p é V

**Como negar diferentes tipos de frases:**

| Tipo | Afirmação | Negação |
|------|-----------|---------|
| Afirmativa simples | "O ACS trabaja no posto." | "O ACS NÃO trabaja no posto." |
| "Todo" | "Todos foram cadastrados." | "Algum NÃO foi cadastrado." |
| "Algum" | "Algum morador foi visitado." | "Nenhum morador foi visitado." |
| "Nenhum" | "Nenhum caso foi identificado." | "Algum caso foi identificado." |
| "Apenas" | "Apenas enfermeiros aplicam." | "Existe alguém que não é enfermeiro que aplica." |

**Dupla Negação:**
¬(¬p) ≡ p
"Não é verdade que não fui à reunião" = "Fui à reunião"

---

## 2. Conjunção (∧)

A conjunção é **verdadeira** apenas quando **ambas** as proposições são verdadeiras.

**Tabela-verdade (preview):**

| p | q | p ∧ q |
|---|---|-------|
| V | V | **V** |
| V | F | F |
| F | V | F |
| F | F | F |

**Exemplos no contexto do ACS:**
- p: "O ACS visitou a família" ∧ q: "O ACS preencheu o prontuário"
- Resultado: A visita foi completa SOMENTE se AMBAS forem feitas.

**Palavras que indicam conjunção:**
- "e" → mais comum
- "mas" → adiciona contraste
- "todavia" → indica oposição suave
- "porém" → indica quebra
- "contudo" → indica adversidade

---

## 3. Disjunção (∨)

A disjunção é **verdadeira** quando **pelo menos uma** das proposições é verdadeira.

**Tabela-verdade:**

| p | q | p ∨ q |
|---|---|-------|
| V | V | **V** |
| V | F | **V** |
| F | V | **V** |
| F | F | F |

**Importante:** Na lógica clássica, "ou" é **inclusivo** (pode ser as duas). Se a questão usar "ou...ou" (ou exclusivo),我们会另行说明.

**Exemplos:**
- p: "O paciente tem febre" ∨ q: "O paciente tem dor"
- → Verdadeiro se o paciente tem pelo menos um sintoma

**Exemplo de "ou exclusivo" (disjunção exclusiva):**
- "Ou você vai à reunião ou você fica no plantão."
- Só uma opção pode ser verdadeira, nunca ambas.

---

## 4. Condicional (→)

O condicional "se p, então q" é **falso** apenas quando p é verdadeiro e q é falso.

**Tabela-verdade:**

| p | q | p → q |
|---|---|-------|
| V | V | **V** |
| V | F | **F** |
| F | V | **V** |
| F | F | **V** |

**Como memorizar:** O condicional só "quebra" quando a premissa (p) é verdadeira e a conclusão (q) é falsa.

**Formas equivalentes do condicional:**
- "Se p, então q"
- "q, se p"
- "p implica q"
- "p é suficiente para q"
- "q é necessário para p"

**Exemplo:**
- "Se o cidadão tem sintomas gripais, deve fazer isolamento." 
- p: "tem sintomas gripais" → q: "deve fazer isolamento"
- Se alguém TEM sintomas E NÃO faz isolamento → a frase é FALSA.
- Se alguém NÃO tem sintomas → a frase é VERDADEIRA (não importa se faz isolamento ou não).

---

## 5. Bicondicional (↔)

O bicondicional "p se e somente se q" é **verdadeiro** quando ambas têm o **mesmo valor**.

**Tabela-verdade:**

| p | q | p ↔ q |
|---|---|-------|
| V | V | **V** |
| V | F | F |
| F | V | F |
| F | F | **V** |

**Interpretação:** "p ↔ q" significa: p implica q E q implica p.

**Exemplo:**
- "O cidadão recebe visitas do ACS se e somente se está cadastrado no programa."
- Significa: Se está cadastrado → recebe visitas E Se recebe visitas → está cadastrado.

---

## Ordem de Precedência (Prioridade)

Quando há vários conectivos, respeite esta ordem:

1. **¬** (negação) — avaliada primeiro
2. **∧** (conjunção)
3. **∨** (disjunção)
4. **→** (condicional)
5. **↔** (bicondicional) — avaliado por último

**Exemplo:**
¬p ∧ q → r significa: ((¬p) ∧ q) → r

Parênteses sempre têm prioridade máxima.

---

## Conectivos em Ação: Exemplos Resolvidos

### Exemplo 1: Identificando Conectivos

**"O ACS deve cadastrar famílias E atualizar cadastros, MAS apenas se estiver capacitado."**

- p: "O ACS cadastra famílias"
- q: "O ACS atualiza cadastros"
- r: "O ACS está capacitado"

Forma: (p ∧ q) → r

---

### Exemplo 2: Avaliando Condicional

**"Se o paciente apresenta febre E dor de cabeça, então deve procurar atendimento."**

Se um paciente tem febre E dor de cabeça E NÃO procura atendimento, o condicional é **falso**.
Se o paciente não tem algum sintoma, o condicional é **verdadeiro**.

---

### Exemplo 3: Desconstruindo Bicondicional

**"Você recebe o benefício se e somente se está cadastrado."**

- p: "Você recebe o benefício"
- q: "Você está cadastrado"

Forma: p ↔ q

Isso equivale a: (p → q) ∧ (q → p)

---

## Dicas para Provas

1. **Substitua palavras por símbolos:** Primeiro traduza para lógica, depois avalie.
2. **Cuidado com "mas":** "Mas" é conjunção (∧), não disjunção.
3. **"Se" sempre introduz o antecedente:** Em "Se A, então B", A é sempre p (antecedente).
4. **Condicional é sensível à direção:** "Se p, então q" ≠ "Se q, então p".
5. **Negue corretamente:** "Algum" vira "Nenhum" e vice-versa.

---

## Questões de Fixação

**Questão 1:**
Qual é a tabela-verdade correta para p ∧ q?

```
a)  V V → V        c)  V V → F
    V F → F            V F → V
    F V → F            F V → F
    F F → V            F F → V

b)  V V → V        d)  V V → V
    V F → V            V F → F
    F V → V            F V → F
    F F → F            F F → F
```

**Resposta: D** — Conjunção só é verdadeira quando ambas são V.

---

**Questão 2:**
A frase "Se não chover, então vamos à reunião" tem qual forma simbólica?
- a) ¬p → q
- b) p → ¬q
- c) ¬p ∧ q
- d) p ↔ ¬q

**Resposta: A** — p: "chove", q: "vamos à reunião". "Se não chover (¬p), então vamos (q)".

---

**Questão 3:**
Considere: p: "O ACS foi capacitado" e q: "O ACS aplica vacina". Qual alternativa representa "O ACS foi capacitado E aplica vacina"?
- a) p ∨ q
- b) p → q
- c) p ∧ q
- d) ¬p ∧ q

**Resposta: C** — "E" indica conjunção.

---

**Questão 4:**
Em qual caso o condicional p → q é FALSO?
- a) p = V e q = V
- b) p = V e q = F
- c) p = F e q = V
- d) p = F e q = F

**Resposta: B** — Só é falso quando o antecedente é verdadeiro e o consequente é falso.

---

**Questão 5:**
(Adaptada - CESGRANRIO) Dadas as proposições p: "Hoje é segunda" e q: "Vou ao trabalho", qual é a tradução de "Hoje não é segunda"?
- a) ¬(p ∧ q)
- b) ¬p ∧ q
- c) ¬p
- d) ¬q

**Resposta: C** — Negar p é simplesmente ¬p.

---

## Resumo: Tabela Completa

| Conectivo | Nome | V quando... | Falso quando... |
|-----------|------|-------------|-----------------|
| ¬p | Negação | p é F | p é V |
| p ∧ q | Conjunção | ambos V | pelo menos um F |
| p ∨ q | Disjunção | pelo menos um V | ambos F |
| p → q | Condicional | q é V ou p é F | p é V e q é F |
| p ↔ q | Bicondicional | mesmo valor | valores diferentes |

---

## Referências

**Fonte:** Raciocínio Lógico para Concursos - Teoria e Exercícios (adaptado)