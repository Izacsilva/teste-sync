#!/usr/bin/env python3
"""Send Week 1 topics to 'Estudar Esta Semana' list in Trello."""

import argparse
import json
import os
import sys
import time
from pathlib import Path

API_BASE = "https://api.trello.com/1"
DEFAULT_BOARD_ID = "8pPcUIR6"
DEFAULT_PLAN = "trello-estudos-acs.json"

WEEK1_TOPICS = [
    "Visita domiciliar",
    "Tipos e generos textuais",
    "Principios e diretrizes do SUS",
    "Sistema operacional Windows",
    "Gerenciamento de arquivos",
    "Acompanhamento de gestantes",
    "Aleitamento materno",
    "Logica proposicional",
    "PNAB",
    "Ortografia oficial",
    "Acentuacao grafica",
    "Dengue e arboviroses",
    "Doencas transmissiveis",
    "Word e Excel",
    "Hipertensao e diabetes",
    "Cuidados domiciliares",
    "Vigilancia em saude",
    "Vigilancia epidemiologica",
]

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

DISCIPLINE_LABELS = {
    "Portugues": "green",
    "Informatica": "yellow",
    "Conhecimentos Profissionais": "orange",
    "Raciocinio Logico": "red",
    "SUS e Politicas de Saude": "purple",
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


def card_description(card: dict) -> str:
    return "\n".join([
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
    ])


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
            fake_labels = [
                {"name": "Portugues", "id": "lbl-001", "color": "green"},
                {"name": "Informatica", "id": "lbl-002", "color": "yellow"},
                {"name": "Conhecimentos Profissionais", "id": "lbl-003", "color": "orange"},
                {"name": "Raciocinio Logico", "id": "lbl-004", "color": "red"},
                {"name": "SUS e Politicas de Saude", "id": "lbl-005", "color": "purple"},
            ]
            if "lists" in path:
                return fake_lists
            elif "labels" in path:
                return fake_labels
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
    parser = argparse.ArgumentParser(description="Envia cards da Semana 1 para 'Estudar Esta Semana' no Trello.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--plan", default=DEFAULT_PLAN, help="Caminho do JSON do plano.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra preview sem enviar ao Trello.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    load_dotenv(root / ".env")

    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))

    key = os.environ.get("TRELLO_KEY")
    token = os.environ.get("TRELLO_TOKEN")
    if not args.dry_run and (not key or not token):
        print("Erro: defina TRELLO_KEY e TRELLO_TOKEN no ambiente ou em .env", file=sys.stderr)
        return 1

    client = TrelloClient(key or "", token or "", dry_run=args.dry_run)

    # Get lists from board
    lists = client.request("GET", f"/boards/{args.board_id}/lists", {"fields": "name"})
    list_by_name = {lst["name"]: lst["id"] for lst in lists}

    target_list_id = list_by_name.get("Estudar Esta Semana")
    if not target_list_id:
        print(f"Erro: lista 'Estudar Esta Semana' nao encontrada.", file=sys.stderr)
        print(f"Listas disponiveis: {list(list_by_name.keys())}", file=sys.stderr)
        return 1

    # Get labels
    labels = client.request("GET", f"/boards/{args.board_id}/labels", {"fields": "name,color"})
    label_by_name = {lbl["name"]: lbl["id"] for lbl in labels if lbl.get("name")}

    # Find matching cards from plan
    cards_by_name = {card["name"]: card for card in plan["cards"]}

    print(f"=== SEMANA 1: 18/05 a 24/05 ===")
    print(f"Lista: Estudar Esta Semana")
    print(f"Total de cards: {len(WEEK1_TOPICS)}")
    print()

    created = 0
    skipped = []
    not_found = []

    for i, topic in enumerate(WEEK1_TOPICS, 1):
        card = cards_by_name.get(topic)

        if not card:
            not_found.append(topic)
            print(f"{i}. {topic} - NAO ENCONTRADO no plano")
            continue

        label_name = card["discipline"]
        label_id = label_by_name.get(label_name, "")

        desc = card_description(card)

        if args.dry_run:
            print(f"{i}. {card['name']}")
            print(f"   Disciplina: {card['discipline']} | Peso: {card['weight']}")
            print(f"   Arquivo: {card['file']}")
        else:
            # Create card in target list
            new_card = client.request(
                "POST",
                "/cards",
                {
                    "idList": target_list_id,
                    "name": card["name"],
                    "desc": desc,
                    "idLabels": label_id,
                },
            )

            # Create checklist
            checklist = client.request("POST", f"/cards/{new_card['id']}/checklists", {"name": "Objetivo"})
            checklist_id = checklist["id"]

            for item in CARD_CHECKLIST:
                client.request("POST", f"/checklists/{checklist_id}/checkItems", {"name": item, "checked": "false"})

            print(f"{i}. {card['name']} [OK]")
            time.sleep(0.15)

        created += 1

    print()
    print("=" * 40)
    print(f"Cartoes processados: {created}/{len(WEEK1_TOPICS)}")

    if not_found:
        print(f"Nao encontrados no plano: {not_found}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())