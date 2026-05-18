#!/usr/bin/env python3
"""Delete duplicate cards from Trello. NO duplicate creation allowed."""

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
    parser = argparse.ArgumentParser(description="Delete duplicate cards from Trello.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="Trello board ID.")
    parser.add_argument("--dry-run", action="store_true", help="Preview only, no deletion.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    load_dotenv(root / ".env")

    key = os.environ.get("TRELLO_KEY")
    token = os.environ.get("TRELLO_TOKEN")
    if not args.dry_run and (not key or not token):
        print("Erro: defina TRELLO_KEY e TRELLO_TOKEN", file=sys.stderr)
        return 1

    client = TrelloClient(key or "", token or "", dry_run=args.dry_run)

    # Get all cards
    all_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    
    # Group by name
    by_name = defaultdict(list)
    for card in all_cards:
        by_name[card["name"]].append(card)

    print("=== DELETING DUPLICATE CARDS ===\n")
    print(f"Total cards: {len(all_cards)}")
    print(f"Unique cards: {len(by_name)}")
    print()

    deleted = 0
    for name, cards in sorted(by_name.items()):
        if len(cards) == 1:
            continue

        print(f"⚠️  '{name}': {len(cards)} copies")

        # Keep the first one (by earliest position), delete the rest
        keep = cards[0]
        archive = cards[1:]

        print(f"   Keeping: {keep['id'][:8]}...")
        
        for card in archive:
            if args.dry_run:
                print(f"   [dry-run] Would DELETE: {card['id'][:8]}...")
            else:
                client.request("DELETE", f"/cards/{card['id']}")
                print(f"   ❌ DELETED: {card['id'][:8]}...")
                time.sleep(0.15)
            deleted += 1

        print()

    print("=" * 50)
    print(f"DONE! Deleted: {deleted}")
    print("=" * 50)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())