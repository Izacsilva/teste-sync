# Diagramas Lógicos

**Disciplina:** Raciocínio Lógico
**Questões:** 5
**Concurso:** Porto Calvo - Agente Comunitário de Saúde

---

## Introdução aos Diagramas Lógicos

Diagramas lógicos são representações visuais que ajudam a compreender relações entre conjuntos e proposições categóricas. São especialmente úteis para resolver problemas de lógica com "Todo", "Algum" e "Nenhum".

---

## Proposições Categóricas

Existem quatro tipos fundamentais:

| Tipo | Simbolo | Estrutura | Exemplo |
|------|---------|-----------|---------|
| **Universal Afirmativa** | A | Todo A é B | "Todo ACS é agente de saúde" |
| **Universal Negativa** | E | Nenhum A é B | "Nenhum médico é ACS" |
| **Particular Afirmativa** | I | Algum A é B | "Algum morador é doente" |
| **Particular Negativa** | O | Algum A não é B | "Algum morador não foi visitado" |

**Diagrama padrão:**

```
Universal Afirmativa (A): Todo A é B
┌─────────────────┐
│   A            │░░░░░░░░░
│                 │░░░ B ░░░
│                 │░░░░░░░░
└─────────────────┘
O conjunto A está inteiramente contido em B.

Universal Negativa (E): Nenhum A é B
┌───┐     ┌───┐
│ A │     │ B │
└───┘     └───┘
Os conjuntos A e B não possuem interseção.

Particular Afirmativa (I): Algum A é B
┌───────┐
│ A     │───┐
│   ┌───┼───┤
│   │B  │   │
└───┴───┴───┘
Existe pelo menos um elemento em comum.

Particular Negativa (O): Algum A não é B
┌───────┐   ┌───┐
│ A     │   │ B │
│       │   └───┘
└───────┘
Existe pelo menos um A que não está em B.
```

---

## Regras de Conversão (Quadrado de Oposição)

```
        A (Universal Afirmativa)
       ┌───────────────────────┐
       │  Contrárias          │
       │       O (Particular Negativa)
       │  Contraditórias      │
       │  Subalternas         │
       │  Subalternas         │
       │  Contraditórias      │
       │  Subcontrárias       │
       │       I (Particular Afirmativa)
       │  Contrárias          │
       └───────────────────────┘
        E (Universal Negativa)
```

### Relações

| Relação | Entre | Propriedade |
|---------|-------|-------------|
| **Contrárias** | A e E | Podem ser ambas falsas, nunca ambas verdadeiras |
| **Contraditórias** | A e O, E e I | Sempre têm valores opostos |
| **Subalternas** | A e I, E e O | Se A é V → I é V; Se I é F → A é F |
| **Subcontrárias** | I e O | Podem ser ambas verdadeiras, nunca ambas falsas |

---

## Diagramas de Euler

### Exemplo 1: Representando "Todo brasileiro é honesto"

```
  ┌─────────────────────────┐
  │    BRASILEIROS          │
  │  ┌─────────────────┐     │
  │  │    HONESTOS     │     │
  │  │                 │     │
  │  │                 │     │
  │  └─────────────────┘     │
  └─────────────────────────┘

Significado: Todos os honestos estão no grupo brasileiros.
NÃO significa que todo brasileiro é honesto!
Para representar "Todo A é B" → A dentro de B.
```

### Exemplo 2: Representando "Algum professor é músico"

```
  ┌─────────────────────────┐
  │           PROFESSORES   │
  │      ┌──────────────┐   │
  │      │   MÚSICOS    │   │
  │      └──────────────┘   │
  │                         │
  └─────────────────────────┘

Significado: Existe uma região de interseção.
Pode ser uma pequena parte em comum.
```

### Exemplo 3: "Nenhum gato é mamífero" (FALSO!)

```
  ┌───┐           ┌───┐
  │ G │           │ M │
  └───┘           └───┘
```

Na lógica, "Nenhum A é B" significa que A e B são disjuntos (sem interseção).

---

## Resolvendo Problemas com Diagramas

### Problema Tipo 1: Silogismos

**Premissas:**
1. Todo brasileiro é sul-americano.
2. Todo sul-americano é americano.

**Pergunta:** O que podemos concluir?

**Diagrama:**

```
        ┌─────────────────────────┐
        │   AMERICANO             │
        │    ┌─────────────────┐  │
        │    │  SUL-AMERICANO  │  │
        │    │   ┌───────────┐ │  │
        │    │   │ BRASILEIRO│ │  │
        │    │   └───────────┘ │  │
        │    └─────────────────┘  │
        └─────────────────────────┘
```

**Conclusão:** Todo brasileiro é americano. ✅

---

### Problema Tipo 2: Interseção Possível

**Premissas:**
1. Todo agente de saúde é servidor público.
2. Algum ACS é enfermeiro.

**Diagrama:**

```
  ┌───────────────────────────┐
  │     SERVIDOR PÚBLICO      │
  │    ┌─────────────────┐    │
  │    │   AGENTE SAÚDE  │    │
  │    │  ┌───────────┐  │    │
  │    │  │ ENFERMEIRO│  │    │
  │    │  └───────────┘  │    │
  │    │   ┌─────┐       │    │
  │    │   │ ACS │       │    │
  │    │   └─────┘       │    │
  │    └─────────────────┘    │
  └───────────────────────────┘
```

**Conclusão:** Algum enfermeiro é agente de saúde. ✅

---

### Problema Tipo 3: Determinando Verdade

**Premissas:**
1. Todo ACS é trabalhador de saúde.
2. Nenhum médico é ACS.

**Pergunta:** "Algum trabalhador de saúde é médico" é verdadeiro, falso ou indeterminado?

**Diagrama:**

```
  ┌───────────────────────────┐
  │   TRABALHADOR DE SAÚDE    │
  │  ┌─────────────────┐      │
  │  │      ACS        │      │
  │  │                 │      │
  │  └─────────────────┘      │
  │                          │
  │  ┌─────────────────┐     │
  │  │     MÉDICO       │     │
  │  │  (não intersecta)│     │
  │  └─────────────────┘     │
  └───────────────────────────┘
```

**Resposta:** INDETERMINADO — pode ser verdadeiro ou falso. Não há informação suficiente.

---

## Técnica de Resolução Passo a Passo

### Passo 1: Identifique as premissas e suas formas
- "Todo A é B" → A ⊂ B
- "Algum A é B" → A ∩ B ≠ ∅
- "Nenhum A é B" → A ∩ B = ∅
- "Algum A não é B" → ∃x ∈ A tal que x ∉ B

### Passo 2: Desenhe o diagrama
1. Comece pelas premissas universais (Todo, Nenhum)
2. Depois posicione as particulares (Algum)

### Passo 3: Analise a conclusão
Verifique se a conclusão é:
- **必然 verdadeira** (necessariamente verdadeira)
- **必然 falsa** (necessariamente falsa)
- **Indeterminada** (pode ser V ou F dependendo do caso)

---

## Dicas para Provas

1. **Universal primeiro:** Sempre desenhe as premissas universais antes das particulares.
2. **Círculos sobrepostos:** Use círculos (Euler) para interseções variáveis.
3. **Região de interseção:** Se diz "Algum A é B", a interseção deve existir, mas pode ser mínima.
4. **Nenhum significa disjunto:** Conjuntos sem contato.
5. **Teste todos os casos:** Quando há "Algum", considere diferentes posições possíveis.

---

## Questões de Fixação

**Questão 1:**
Considere: "Todo ACS é agente de saúde" e "Todo agente de saúde é servidor público". Qual conclusão é válida?
- a) Algum servidor público é ACS
- b) Todo ACS é servidor público
- c) Nenhum ACS é servidor público
- d) Todo servidor público é ACS

**Resposta: B** — Por transitividade: ACS ⊂ Agente ⊂ Servidor → ACS ⊂ Servidor.

---

**Questão 2:**
Dadas as premissas:
- Todo médico é graduado
- Algum médico é professor

Conclui-se necessariamente que:
- a) Todo graduado é médico
- b) Algum graduado é professor
- c) Nenhum graduado é professor
- d) Algum professor é médico

**Resposta: B** — Se algum médico é professor e todo médico é graduado, então algum professor é graduado.

---

**Questão 3:**
A proposição "Nenhum brasileiro é europeu" é:
- a) Universal Afirmativa (A)
- b) Universal Negativa (E)
- c) Particular Afirmativa (I)
- d) Particular Negativa (O)

**Resposta: B** — Universal Negativa (E): Nenhum A é B.

---

**Questão 4:**
Assinale a representação correta de "Algum A é B":

```
a)  ┌───┐   ┌───┐     c)  ┌───────┐
    │ A │   │ B │          │A       │
    └───┘   └───┘          │┌─────┐│
                            ││ B  ││
b)      ┌───┐               │└─────┘│
        │A B│               └───────┘
        └───┘

d)  ┌────────────┐
    │ A           │
    │      ┌───┐  │
    │      │ B │  │
    │      └───┘  │
    └────────────┘
```

**Resposta: C** — Interseção não vazia, mas não contido.

---

**Questão 5:**
Se a premisa é "Todo A é B", a conclusão "Algum B é A" é:
- a) Necessariamente verdadeira
- b) Necessariamente falsa
- c) Indeterminada
- d) Contraditória

**Resposta: A** — Se A está contido em B, então existe pelo menos um B que é A (a própria região de A).

---

## Resumo dos Diagramas

| Premissa | Diagrama |
|----------|----------|
| Todo A é B | A dentro de B |
| Nenhum A é B | A e B separados |
| Algum A é B | A e B se cruzam |
| Algum A não é B | Parte de A fora de B |

---

## Referências

**Fonte:** Raciocínio Lógico para Concursos - Teoria e Exercícios (adaptado)