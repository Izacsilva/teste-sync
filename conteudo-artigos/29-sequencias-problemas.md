# Sequências e Problemas de Lógica

**Disciplina:** Raciocínio Lógico
**Questões:** 5
**Concurso:** Porto Calvo - Agente Comunitário de Saúde

---

## Introdução

Sequências lógicas são padrões que seguem uma regra определенную. Identificar o padrão é a chave para resolver problemas envolvendo sequências numéricas, alfabéticas ou mistas.

---

## Sequências Numéricas

### 1. Progressão Aritmética (PA)

**Definição:** Cada termo é obtido somando-se uma constante (razão) ao anterior.

**Fórmula do termo geral:** aₙ = a₁ + (n-1) × r

Onde:
- a₁ = primeiro termo
- r = razão (diferença entre termos)
- n = posição do termo

**Exemplo:** 3, 7, 11, 15, 19, ...

- a₁ = 3
- r = 4 (7-3 = 4)
- a₁₀ = 3 + (10-1) × 4 = 3 + 36 = **39**

---

### 2. Progressão Geométrica (PG)

**Definição:** Cada termo é obtido multiplicando-se o anterior por uma constante (razão).

**Fórmula do termo geral:** aₙ = a₁ × q^(n-1)

**Exemplo:** 2, 6, 18, 54, ...
- a₁ = 2
- q = 3
- a₅ = 2 × 3^(5-1) = 2 × 81 = **162**

---

### 3. Sequências com Padrões Mistos

**Exemplo:** 1, 3, 6, 10, 15, 21, ...

Esta é a sequência de **números triangulares**: a diferença aumenta em 1 a cada etapa.

```
1, 3, 6, 10, 15, 21, ...
   +2  +3  +4  +5  +6
```

aₙ = n(n+1)/2

---

## Padrões Comuns em Questões

### Padrão 1: Diferenças consecutivas

**Sequência:** 5, 9, 14, 20, 27, 35, ...

| Diferença | 4 | 5 | 6 | 7 | 8 |
|-----------|---|---|---|---|---|
| Sequência | 5 | 9 | 14 | 20 | 27 | 35 |

Próximo: 35 + 9 = **44**

---

### Padrão 2: Operação com posição

**Sequência:** 2, 6, 12, 20, 30, 42, ...

Observe: n² + n
- 1² + 1 = 2
- 2² + 2 = 6
- 3² + 3 = 12
- 4² + 4 = 20
- 5² + 5 = 30
- 6² + 6 = 42

Próximo: 7² + 7 = **56**

---

### Padrão 3: Produto das posições

**Sequência:** 2, 6, 12, 20, 30, 42, ...

Observe: n(n+1)
- 1×2 = 2
- 2×3 = 6
- 3×4 = 12
- 4×5 = 20
- 5×6 = 30
- 6×7 = 42

Próximo: 7×8 = **56**

---

## Sequências Alfabéticas

### Padrão com alfabeto

**Exemplo:** A, C, F, J, ...

| Letra | Posição | Padrão |
|-------|---------|--------|
| A | 1 | +2 |
| C | 3 | +3 |
| F | 6 | +4 |
| J | 10 | +5 |

Próximo: 10 + 6 = 16 = **P**

---

### Sequência comintervalos variáveis

**Exemplo:** B, E, H, K, N, ...

O padrão é somar 3: B(2), E(5), H(8), K(11), N(14), Q(17)

Próximo: **Q**

---

## Sequências com Duas ou Mais Séries

**Exemplo:** 1, 4, 9, 16, ... e 2, 5, 8, ...

**Série 1:** Quadrados perfeitos: 1², 2², 3², 4², **5² = 25**

**Série 2:** PA com razão 3: 2, 5, 8, 11, **14**

---

## Sequências com Figuras ou Símbolos

### Padrão de rotação

**Exemplo:** ▲ → ● → ▼ → ◆ → ▲ → ● → ...

Padrão: ▲(1), ●(2), ▼(3), ◆(4), ▲(5), ●(6)
Rotação de 4 elementos. Próximo: ▼

### Padrão de movimento

**Exemplo:** Considere um ponteiro que gira 45° no sentido horário a cada passo.
0°, 45°, 90°, 135°, 180°, **225°**

---

## Problemas de Distribuição

### Problema Clássico

**"Distribua 30 maçãs entre 5 pessoas de modo que cada uma receba uma a mais que a anterior."**

**Solução:**
- Seja x a quantidade da primeira pessoa
- Segunda: x+1
- Terceira: x+2
- Quarta: x+3
- Quinta: x+4

x + (x+1) + (x+2) + (x+3) + (x+4) = 30
5x + 10 = 30
5x = 20
x = 4

**Resposta:** 4, 5, 6, 7, 8 maçãs

---

## Problemas de Idades

### Exemplo

**O pai tem 40 anos e o filho tem 10. Daqui a quantos anos o pai terá o triplo da idade do filho?**

**Método:** 40 + x = 3(10 + x)
40 + x = 30 + 3x
40 - 30 = 3x - x
10 = 2x
x = **5 anos**

---

## Dicas para Provas

1. **Calcule a diferença:** A primeira coisa a fazer é encontrar as diferenças entre termos consecutivos.
2. **Procure padrão de PA/PG:** Se as diferenças são constantes → PA. Se as razões são constantes → PG.
3. **Quebre em séries:** Se há duas sequências entrelaçadas, separe-as.
4. **Use a posição:** Muitos padrões usam o número da posição (n) na fórmula.
5. **Teste os primeiros:** Verifique se sua regra funciona nos 2-3 primeiros termos.

---

## Questões de Fixação

**Questão 1:**
Qual o próximo número da sequência: 2, 6, 12, 20, 30, 42, ?
- a) 52
- b) 54
- c) 56
- d) 58

**Resposta: C** — Padrão: n(n+1). 7×8 = 56

---

**Questão 2:**
Na PA (3, 8, 13, ...), o 15º termo é:
- a) 63
- b) 68
- c) 73
- d) 78

**Resposta: C** — a₁₅ = 3 + (15-1)×5 = 3 + 70 = 73

---

**Questão 3:**
A sequência A, D, G, J, ... tem como próximo termo:
- a) L
- b) M
- c) K
- d) N

**Resposta: B** — Soma 3 no alfabeto: M(13)

---

**Questão 4:**
Complete: 100, 95, 85, 70, 50, ?
- a) 35
- b) 30
- c) 25
- d) 20

**Resposta: C** — Diferenças: -5, -10, -15, -20, **-25** → 50-25 = **25**

---

**Questão 5:**
Em uma PG, o primeiro termo é 3 e a razão é 2. O 6º termo é:
- a) 48
- b) 64
- c) 96
- d) 128

**Resposta: C** — a₆ = 3 × 2^(6-1) = 3 × 32 = 96

---

## Formulário Rápido

| Tipo | Fórmula |
|------|---------|
| PA | aₙ = a₁ + (n-1)r |
| PG | aₙ = a₁ × q^(n-1) |
| Soma PA | S = n(a₁ + aₙ)/2 |
| Soma PG finita | S = a₁(q^n - 1)/(q-1) |
| Números triangulares | n(n+1)/2 |
| Quadrados perfeitos | n² |

---

## Referências

**Fonte:** Raciocínio Lógico para Concursos - Teoria e Exercícios (adaptado)