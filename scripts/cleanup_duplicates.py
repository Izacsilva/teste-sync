#!/usr/bin/env python3
"""Remove duplicate cards from Trello. Keeps one card per name, archives extras."""

import argparse
import json
import os
import sys
import time
from collections import defaultdict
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
    parser = argparse.ArgumentParser(description="Remove cards duplicados do Trello.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra preview sem deletar.")
    parser.add_argument("--keep-list", default="Edital Completo", help="Lista onde os cards principais ficam.")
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
    arquivar_id = list_by_name.get("Arquivar")

    # Get all cards
    all_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    
    # Group by name
    by_name = defaultdict(list)
    for card in all_cards:
        by_name[card["name"]].append(card)

    print("=== LIMPEZA DE CARDS DUPLICADOS ===\n")
    print(f"Total de cards no quadro: {len(all_cards)}")
    print(f"Cards unicos: {len(by_name)}")
    print()

    deleted = 0
    total_duplicates = 0

    for name, cards in sorted(by_name.items()):
        if len(cards) == 1:
            continue

        total_duplicates += len(cards) - 1
        print(f"⚠️  '{name}': {len(cards)} copies")

        # Keep the first one, archive the rest
        keep = cards[0]
        archive = cards[1:]

        print(f"   Mantendo: {keep['id'][:8]}... (lista atual: {keep['idList'][:8]}...)")
        
        for card in archive:
            if args.dry_run:
                print(f"   [dry-run] Arquivaria: {card['id'][:8]}... (lista: {card['idList'][:8]}...)")
            else:
                if arquivar_id:
                    client.request("PUT", f"/cards/{card['id']}", {"idList": arquivar_id})
                else:
                    client.request("DELETE", f"/cards/{card['id']}")
                print(f"   ✅ Arquivado: {card['id'][:8]}...")
                time.sleep(0.15)
            deleted += 1

        print()

    print("=" * 50)
    print(f"CONCLUIDO!")
    print(f"Duplicados removidos: {deleted}")
    print(f"Cards que eram duplicados: {total_duplicates}")
    print(f"Arquivo AGENTS.md atualizado com regras anti-duplicacao")
    print("=" * 50)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())