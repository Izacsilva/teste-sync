#!/usr/bin/env python3
"""Create a Trello study board from a JSON plan.

Required environment variables for real API calls:
  TRELLO_KEY
  TRELLO_TOKEN
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


API_BASE = "https://api.trello.com/1"
DEFAULT_PLAN = "trello-estudos-acs.json"
DEFAULT_LIST = "Edital Completo"
CARD_CHECKLIST = [
    "Estudar teoria",
    "Fazer anotacoes no caderno",
    "Resolver questoes",
    "Corrigir questoes",
    "Registrar erros",
    "Agendar revisao 24h",
    "Agendar revisao 7 dias",
    "Agendar revisao 30 dias",
]


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


class TrelloClient:
    def __init__(self, key: str, token: str, dry_run: bool = False) -> None:
        self.key = key
        self.token = token
        self.dry_run = dry_run
        self._counter = 0

    def request(self, method: str, path: str, params: dict[str, Any] | None = None) -> Any:
        params = params or {}
        params["key"] = self.key
        params["token"] = self.token

        if self.dry_run:
            self._counter += 1
            fake_id = f"dry-{self._counter:04d}"
            name = params.get("name") or params.get("idBoard") or path
            print(f"[dry-run] {method} {path} :: {name}")
            return {"id": fake_id, "name": name, "url": f"https://trello.com/dry-run/{fake_id}"}

        data = None if method == "GET" else urlencode(params).encode("utf-8")
        query = f"?{urlencode(params)}" if method == "GET" else ""
        request = Request(f"{API_BASE}{path}{query}", data=data, method=method)
        request.add_header("Content-Type", "application/x-www-form-urlencoded")

        try:
            with urlopen(request, timeout=30) as response:
                body = response.read().decode("utf-8")
                return json.loads(body) if body else {}
        except HTTPError as error:
            body = error.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Trello API error {error.code} on {path}: {body}") from error
        except URLError as error:
            raise RuntimeError(f"Network error calling Trello API on {path}: {error}") from error


def card_description(card: dict[str, Any]) -> str:
    return "\n".join(
        [
            "## Assunto",
            "",
            f"Disciplina: {card['discipline']}",
            f"Peso: {card.get('weight', '')}",
            f"Arquivo no Obsidian: {card.get('file', '')}",
            "Pagina do caderno:",
            "",
            "## Desempenho",
            "",
            "Data:",
            "Questoes feitas:",
            "Acertos:",
            "Erros:",
            "Percentual:",
            "",
            "## Erros importantes",
            "",
            "-",
            "-",
            "-",
            "",
            "## Proxima acao",
            "",
            "-",
        ]
    )


def create_board(client: TrelloClient, plan: dict[str, Any], board_id: str | None) -> dict[str, Any]:
    if board_id:
        print(f"Usando quadro existente: {board_id}")
        return {"id": board_id, "name": plan["board_name"], "url": f"https://trello.com/b/{board_id}"}

    print(f"Criando quadro: {plan['board_name']}")
    return client.request(
        "POST",
        "/boards/",
        {
            "name": plan["board_name"],
            "desc": plan.get("board_description", ""),
            "defaultLists": "false",
            "prefs_permissionLevel": "private",
        },
    )


def create_lists(client: TrelloClient, board_id: str, list_names: list[str]) -> dict[str, str]:
    list_ids: dict[str, str] = {}
    for position, name in enumerate(list_names, start=1):
        result = client.request(
            "POST",
            "/lists",
            {
                "name": name,
                "idBoard": board_id,
                "pos": str(position),
            },
        )
        list_ids[name] = result["id"]
    return list_ids


def create_labels(client: TrelloClient, board_id: str, labels: list[dict[str, str]]) -> dict[str, str]:
    label_ids: dict[str, str] = {}
    for label in labels:
        result = client.request(
            "POST",
            "/labels",
            {
                "name": label["name"],
                "color": label["color"],
                "idBoard": board_id,
            },
        )
        label_ids[label["name"]] = result["id"]
    return label_ids


def create_checklist(client: TrelloClient, card_id: str) -> None:
    checklist = client.request(
        "POST",
        f"/cards/{card_id}/checklists",
        {
            "name": "Objetivo",
        },
    )
    checklist_id = checklist["id"]

    for item in CARD_CHECKLIST:
        client.request(
            "POST",
            f"/checklists/{checklist_id}/checkItems",
            {
                "name": item,
                "checked": "false",
            },
        )


def create_cards(
    client: TrelloClient,
    cards: list[dict[str, Any]],
    list_id: str,
    label_ids: dict[str, str],
) -> None:
    for position, card in enumerate(cards, start=1):
        names = [card["discipline"]]
        if card.get("priority"):
            names.append("Alta prioridade")
        names.extend(card.get("extra_labels", []))

        ids = [label_ids[name] for name in names if name in label_ids]
        result = client.request(
            "POST",
            "/cards",
            {
                "idList": list_id,
                "name": card["name"],
                "desc": card_description(card),
                "idLabels": ",".join(ids),
                "pos": str(position),
            },
        )
        create_checklist(client, result["id"])
        if not client.dry_run:
            time.sleep(0.15)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Cria quadro, listas, etiquetas e cartoes no Trello.")
    parser.add_argument("--plan", default=DEFAULT_PLAN, help="Caminho do arquivo JSON do plano.")
    parser.add_argument("--board-id", help="ID de um quadro Trello existente. Se omitido, cria um novo quadro.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra o que seria criado sem chamar a API.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    load_dotenv(root / ".env")

    key = os.environ.get("TRELLO_KEY")
    token = os.environ.get("TRELLO_TOKEN")
    if not args.dry_run and (not key or not token):
        print("Erro: defina TRELLO_KEY e TRELLO_TOKEN no ambiente ou em um arquivo .env.", file=sys.stderr)
        return 1

    plan_path = Path(args.plan)
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    client = TrelloClient(key or "dry-key", token or "dry-token", dry_run=args.dry_run)

    board = create_board(client, plan, args.board_id)
    board_id = board["id"]
    lists = create_lists(client, board_id, plan["lists"])
    labels = create_labels(client, board_id, plan["labels"])
    create_cards(client, plan["cards"], lists[DEFAULT_LIST], labels)

    print("")
    print("Concluido.")
    print(f"Quadro: {board.get('name', plan['board_name'])}")
    print(f"URL: {board.get('url', '')}")
    print(f"Listas criadas: {len(lists)}")
    print(f"Etiquetas criadas: {len(labels)}")
    print(f"Cartoes criados: {len(plan['cards'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
