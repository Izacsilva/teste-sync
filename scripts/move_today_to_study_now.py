#!/usr/bin/env python3
"""Move today's cards to 'Estudo Hoje' in Trello."""

import argparse
import json
import os
import sys
import time
from pathlib import Path

API_BASE = "https://api.trello.com/1"
DEFAULT_BOARD_ID = "8pPcUIR6"

DAY_TOPICS = {
    0: "sunday",
    1: "monday",
    2: "tuesday",
    3: "wednesday",
    4: "thursday",
    5: "friday",
    6: "saturday",
}

WEEKS_DATA = {
    1: {
        "monday": ["Visita domiciliar", "Tipos e generos textuais"],
        "tuesday": ["Principios e diretrizes do SUS", "Sistema operacional Windows", "Gerenciamento de arquivos"],
        "wednesday": ["Acompanhamento de gestantes", "Aleitamento materno", "Logica proposicional", "Conectivos logicos"],
        "thursday": ["PNAB", "Ortografia oficial", "Acentuacao grafica"],
        "friday": ["Dengue e arboviroses", "Doencas transmissiveis", "Word e Excel"],
        "saturday": ["Hipertensao e diabetes", "Cuidados domiciliares", "Vigilancia em saude"],
    },
    2: {
        "monday": ["Papel do ACS no SUS", "Acompanhamento de criancas", "Concordancia verbal e nominal"],
        "tuesday": ["Rede de Atencao a Saude", "Hardware e software", "Internet e navegacao"],
        "wednesday": ["Saude do idoso", "Alimentacao saudavel", "Tabelas-verdade", "Equivalencias logicas"],
        "thursday": ["Vigilancia epidemiologica", "Coesao e coerencia textual", "Pontuacao"],
        "friday": ["Violencia domestica", "Perifericos", "Teclas de atalho"],
        "saturday": ["Saude mental", "Vigilancia sanitaria"],
    },
}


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
    parser = argparse.ArgumentParser(description="Move cards de hoje para 'Estudo Hoje'.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--week", type=int, default=1, help="Número da semana atual.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra preview sem mover.")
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

    from datetime import datetime
    today = datetime.now()
    day_name = DAY_TOPICS.get(today.weekday(), "sunday")

    week = args.week
    if week not in WEEKS_DATA:
        print(f"Erro: semana {week} não mapeada", file=sys.stderr)
        return 1

    topics = WEEKS_DATA[week].get(day_name, [])
    
    if not topics:
        print(f"Aviso: não há assuntos definidos para {day_name} na semana {week}")
        print("Verificando se ainda é fim de semana (sábado)...")
        
        if today.weekday() == 6:
            print("É domingo - dia de simulado!")
            print("Verifique 'Estudar Esta Semana' para o simulado.")
            return 0
        return 0

    # Get lists
    lists = client.request("GET", f"/boards/{args.board_id}/lists", {"fields": "name"})
    list_by_name = {lst["name"]: lst["id"] for lst in lists}

    target_list_id = list_by_name.get("Estudo Hoje")
    study_week_id = list_by_name.get("Estudar Esta Semana")
    
    if not target_list_id:
        print(f"Erro: lista 'Estudo Hoje' não encontrada.", file=sys.stderr)
        return 1

    # Get all cards
    all_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    cards_by_name = {card["name"]: card for card in all_cards}

    print(f"=== HOJE ({today.strftime('%d/%m/%Y')}) - {day_name.upper()} ===")
    print(f"Semana {week}\n")
    print(f"Assuntos: {len(topics)}\n")

    moved = 0
    not_found = []
    already_there = []

    for topic in topics:
        if topic not in cards_by_name:
            not_found.append(topic)
            print(f"  ❌ {topic} - NÃO ENCONTRADO")
            continue

        card = cards_by_name[topic]
        current_list_id = card.get("idList")

        if current_list_id == target_list_id:
            already_there.append(topic)
            print(f"  ⏭️  {topic} - já está em 'Estudo Hoje'")
            continue

        if current_list_id == study_week_id:
            if args.dry_run:
                print(f"  → {topic} (de 'Estudar Esta Semana' -> 'Estudo Hoje')")
            else:
                client.request("PUT", f"/cards/{card['id']}", {"idList": target_list_id})
                print(f"  ✅ {topic}")
                time.sleep(0.15)
            moved += 1
        else:
            print(f"  ⚠️  {topic} - está em outra lista (não em 'Estudar Esta Semana')")

    print()
    print("=" * 50)
    print(f"Hoje - Movidos: {moved}/{len(topics)}")
    if not_found:
        print(f"Não encontrados: {not_found}")
    if already_there:
        print(f"Já estavam: {already_there}")
    print("=" * 50)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())