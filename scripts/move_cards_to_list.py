#!/usr/bin/env python3
"""Move existing cards to a specific list in Trello. NO duplicate creation."""

import argparse
import json
import os
import sys
import time
from pathlib import Path

API_BASE = "https://api.trello.com/1"
DEFAULT_BOARD_ID = "8pPcUIR6"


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
    parser = argparse.ArgumentParser(description="Move cards existentes para uma lista no Trello.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--list", required=True, help="Nome da lista destino.")
    parser.add_argument("--cards", required=True, help="Nomes dos cards separados por vírgula.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra preview sem mover.")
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

    # Get lists
    lists = client.request("GET", f"/boards/{args.board_id}/lists", {"fields": "name"})
    list_by_name = {lst["name"]: lst["id"] for lst in lists}

    target_list_id = list_by_name.get(args.list)
    if not target_list_id:
        print(f"Erro: lista '{args.list}' nao encontrada.", file=sys.stderr)
        print(f"Listas disponiveis: {list(list_by_name.keys())}", file=sys.stderr)
        return 1

    # Get all cards on board
    all_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    cards_by_name = {card["name"]: card for card in all_cards}

    # Parse card names
    card_names = [c.strip() for c in args.cards.split(",")]

    print(f"=== MOVENDO CARDS PARA '{args.list}' ===\n")

    moved = 0
    not_found = []
    already_there = []

    for card_name in card_names:
        if card_name not in cards_by_name:
            not_found.append(card_name)
            print(f"  ❌ '{card_name}' - NAO ENCONTRADO no quadro")
            continue

        card = cards_by_name[card_name]
        current_list_id = card.get("idList")

        if current_list_id == target_list_id:
            already_there.append(card_name)
            print(f"  ⏭️  '{card_name}' - ja esta na lista '{args.list}'")
            continue

        if args.dry_run:
            print(f"  → '{card_name}' - moveria para '{args.list}'")
        else:
            client.request("PUT", f"/cards/{card['id']}", {"idList": target_list_id})
            print(f"  ✅ '{card_name}' - movido para '{args.list}'")
            time.sleep(0.15)

        moved += 1

    print()
    print("=" * 50)
    print(f"Movidos: {moved}/{len(card_names)}")
    
    if not_found:
        print(f"Nao encontrados: {not_found}")
    
    if already_there:
        print(f"Ja estavam: {already_there}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())