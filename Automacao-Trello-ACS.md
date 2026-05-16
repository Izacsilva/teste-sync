# Automacao Trello - Estudos ACS

Este guia explica como criar automaticamente o quadro do Trello com listas, etiquetas e cartoes do edital.

---

## Arquivos

- `trello-estudos-acs.json`: dados do quadro, listas, etiquetas e cartoes.
- `scripts/create_trello_study_board.py`: script que chama a API do Trello.
- `.env.example`: exemplo de variaveis de ambiente.
- `.gitignore`: protege o arquivo `.env` para nao versionar chave e token.

---

## 1. Criar chave e token do Trello

1. Acesse a area de desenvolvedor do Trello.
2. Gere uma API Key.
3. Gere um Token para sua conta.
4. Copie os dois valores.

Referencias oficiais:

- https://developer.atlassian.com/cloud/trello/guides/rest-api/api-introduction/
- https://support.atlassian.com/trello/docs/getting-started-with-trello-rest-api/

---

## 2. Criar o arquivo `.env`

Copie o exemplo:

```bash
cp .env.example .env
```

Edite o `.env`:

```env
TRELLO_KEY=sua_api_key
TRELLO_TOKEN=seu_token
```

Nunca envie o `.env` para outras pessoas.

---

## 3. Testar sem criar nada

```bash
python3 scripts/create_trello_study_board.py --dry-run
```

Esse comando apenas mostra o que seria criado.

---

## 4. Criar um quadro novo

```bash
python3 scripts/create_trello_study_board.py
```

O script criara:

- 1 quadro privado.
- 10 listas.
- 10 etiquetas.
- 52 cartoes.
- 1 checklist de objetivo em cada cartao.

---

## 5. Usar um quadro Trello existente

Se voce ja criou o quadro manualmente, passe o ID do quadro:

```bash
python3 scripts/create_trello_study_board.py --board-id ID_DO_QUADRO
```

Observacao: nesse modo o script ainda cria as listas, etiquetas e cartoes definidos no JSON.

---

## 6. Editar os cartoes antes de criar

Para alterar assuntos, pesos, arquivos ou prioridades, edite:

```text
trello-estudos-acs.json
```

Campos principais de cada cartao:

```json
{
  "name": "PNAB",
  "discipline": "SUS e Politicas de Saude",
  "weight": "15 questoes em Conhecimentos Especificos",
  "file": "conteudo-artigos/46-pnab.md",
  "priority": true,
  "extra_labels": ["Lei seca"]
}
```

---

## 7. Fluxo recomendado depois da criacao

1. Abra o quadro no Trello.
2. Mova para **Estudar Esta Semana** apenas os assuntos da semana vigente.
3. Todo dia, mova os assuntos do dia para **Hoje**.
4. Durante o estudo, mova o cartao para **Fazendo**.
5. Depois do estudo, mova para **Revisar 24h**.
6. Se o desempenho ficar abaixo de 70%, mova para **Reforco**.
