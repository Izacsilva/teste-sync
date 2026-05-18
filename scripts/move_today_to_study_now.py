#!/usr/bin/env python3
"""Move today's study cards to 'Estudo Hoje' list in Trello."""

import argparse
import json
import os
import sys
import time
from pathlib import Path

API_BASE = "https://api.trello.com/1"
DEFAULT_BOARD_ID = "8pPcUIR6"

# Monday (18/05): Visita domiciliar + tipos textuais
TODAY_TOPICS = [
    "Visita domiciliar",
    "Tipos e generos textuais",
]


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


class TrelloClient:
    def __init__(self, key: str, token: str, dry_run: bool = False):
        self.key = key
        self.token = token
        self.dry_run = dry_run

    def request(self, method: str, path: str, params: dict | None = None) -> any:
        params = params or {}
        params["key"] = self.key
        params["token"] = self.token

        if self.dry_run:
            fake_lists = [
                {"name": "Edital Completo", "id": "list-001"},
                {"name": "Estudar Esta Semana", "id": "list-002"},
                {"name": "Estudo Hoje", "id": "list-003"},
                {"name": "Revisão", "id": "list-004"},
                {"name": "Reforço", "id": "list-005"},
                {"name": "Simulado", "id": "list-006"},
                {"name": "Arquivar", "id": "list-007"},
            ]
            if "lists" in path:
                return fake_lists
            return {}

        from urllib.error import HTTPError, URLError
        from urllib.parse import urlencode
        from urllib.request import Request, urlopen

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
            raise RuntimeError(f"Network error on {path}: {error}") from error


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Move cards de hoje para 'Estudo Hoje' no Trello.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra preview sem enviar ao Trello.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    load_dotenv(root / ".env")

    key = os.environ.get("TRELLO_KEY")
    token = os.environ.get("TRELLO_TOKEN")
    if not args.dry_run and (not key or not token):
        print("Erro: defina TRELLO_KEY e TRELLO_TOKEN no ambiente ou em .env", file=sys.stderr)
        return 1

    client = TrelloClient(key or "", token or "", dry_run=args.dry_run)

    # Get lists from board
    lists = client.request("GET", f"/boards/{args.board_id}/lists", {"fields": "name"})
    list_by_name = {lst["name"]: lst["id"] for lst in lists}

    target_list_id = list_by_name.get("Estudo Hoje")
    if not target_list_id:
        print(f"Erro: lista 'Estudo Hoje' nao encontrada.", file=sys.stderr)
        print(f"Listas disponiveis: {list(list_by_name.keys())}", file=sys.stderr)
        return 1

    # Get cards from "Estudar Esta Semana" list
    study_week_list_id = list_by_name.get("Estudar Esta Semana")
    if not study_week_list_id:
        print(f"Erro: lista 'Estudar Esta Semana' nao encontrada.", file=sys.stderr)
        return 1

    # Get all cards on the board
    all_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    cards_by_name = {card["name"]: card for card in all_cards}

    print(f"=== ESTUDO HOJE: Segunda 18/05 ===")
    print(f"Lista: Estudo Hoje")
    print(f"Total de cards: {len(TODAY_TOPICS)}")
    print()

    moved = 0
    not_found = []

    for i, topic in enumerate(TODAY_TOPICS, 1):
        if topic not in cards_by_name:
            not_found.append(topic)
            print(f"{i}. {topic} - NAO ENCONTRADO no Trello")
            continue

        card = cards_by_name[topic]
        current_list_id = card.get("idList")

        if current_list_id == target_list_id:
            print(f"{i}. {topic} [ja estava]")
            continue

        if args.dry_run:
            print(f"{i}. {topic} [dry-run] moveria para Estudo Hoje")
        else:
            client.request("PUT", f"/cards/{card['id']}", {"idList": target_list_id})
            print(f"{i}. {topic} [OK]")
            time.sleep(0.15)

        moved += 1

    print()
    print("=" * 40)
    print(f"Cartoes movidos: {moved}/{len(TODAY_TOPICS)}")

    if not_found:
        print(f"Nao encontrados no Trello: {not_found}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())