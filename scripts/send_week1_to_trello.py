#!/usr/bin/env python3
"""Send all Week 1 topics to Trello lists."""

import argparse
import json
import os
import sys
import time
from pathlib import Path

API_BASE = "https://api.trello.com/1"
DEFAULT_BOARD_ID = "8pPcUIR6"
DEFAULT_PLAN = "trello-estudos-acs.json"

# Week 1 topics (from HTML)
WEEK1_TOPICS = [
    # Segunda
    ("Visita domiciliar", "Conhecimentos Profissionais", "conteudo-artigos/32-visita-domiciliar.md"),
    ("Tipos e generos textuais", "Portugues", "conteudo-artigos/10-tipos-generos-textuais.md"),
    # Terca
    ("Principios e diretrizes do SUS", "SUS e Politicas de Saude", "conteudo-artigos/45-principios-diretrizes-sus.md"),
    ("Sistema operacional Windows", "Informatica", "conteudo-artigos/13-sistema-operacional-windows.md"),
    ("Gerenciamento de arquivos", "Informatica", "conteudo-artigos/20-gerenciamento-arquivos.md"),
    # Quarta
    ("Acompanhamento de gestantes", "Conhecimentos Profissionais", "conteudo-artigos/33-acompanhamento-gestante.md"),
    ("Aleitamento materno", "Conhecimentos Profissionais", "conteudo-artigos/37-aleitamento-materno.md"),
    ("Logica proposicional", "Raciocinio Logico", "conteudo-artigos/22-logica-proposicional.md"),
    ("Conectivos logicos", "Raciocinio Logico", "conteudo-artigos/23-conectivos-logicos.md"),
    # Quinta
    ("PNAB", "SUS e Politicas de Saude", "conteudo-artigos/46-pnab.md"),
    ("Ortografia oficial", "Portugues", "conteudo-artigos/06-ortografia-oficial.md"),
    ("Acentuacao grafica", "Portugues", "conteudo-artigos/01-acentuacao-grafica.md"),
    # Sexta
    ("Dengue e arboviroses", "Conhecimentos Profissionais", "conteudo-artigos/39-dengue-arboviroses.md"),
    ("Doencas transmissiveis", "Conhecimentos Profissionais", "conteudo-artigos/43-doencas-transmissiveis.md"),
    ("Word e Excel", "Informatica", "conteudo-artigos/16-word-excel.md"),
    # Sabado
    ("Hipertensao e diabetes", "Conhecimentos Profissionais", "conteudo-artigos/35-hipertensao-diabetes.md"),
    ("Cuidados domiciliares", "Conhecimentos Profissionais", "conteudo-artigos/44-cuidados-domiciliares.md"),
    ("Vigilancia em saude", "Conhecimentos Profissionais", "conteudo-artigos/38-vigilancia-saude.md"),
]

# Today's topics (Monday - primeira coisa a estudar)
TODAY_TOPICS = [
    ("Visita domiciliar", "Conhecimentos Profissionais", "conteudo-artigos/32-visita-domiciliar.md"),
    ("Tipos e generos textuais", "Portugues", "conteudo-artigos/10-tipos-generos-textuais.md"),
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


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def card_description(name: str, discipline: str, file: str) -> str:
    return "\n".join([
        "## Assunto",
        "",
        f"Disciplina: {discipline}",
        f"Arquivo no Obsidian: {file}",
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
            if "lists" in path:
                return [
                    {"name": "Edital Completo", "id": "list-001"},
                    {"name": "Estudar Esta Semana", "id": "list-002"},
                    {"name": "Estudo Hoje", "id": "list-003"},
                    {"name": "Revisão", "id": "list-004"},
                    {"name": "Reforço", "id": "list-005"},
                    {"name": "Simulado", "id": "list-006"},
                    {"name": "Arquivar", "id": "list-007"},
                ]
            elif "labels" in path:
                return [
                    {"name": "Portugues", "id": "lbl-001"},
                    {"name": "Informatica", "id": "lbl-002"},
                    {"name": "Conhecimentos Profissionais", "id": "lbl-003"},
                    {"name": "Raciocinio Logico", "id": "lbl-004"},
                    {"name": "SUS e Politicas de Saude", "id": "lbl-005"},
                ]
            return []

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

    study_week_id = list_by_name.get("Estudar Esta Semana")
    study_today_id = list_by_name.get("Estudo Hoje")

    if not study_week_id:
        print(f"Erro: lista 'Estudar Esta Semana' nao encontrada.", file=sys.stderr)
        return 1
    if not study_today_id:
        print(f"Erro: lista 'Estudo Hoje' nao encontrada.", file=sys.stderr)
        return 1

    # Get labels
    labels = client.request("GET", f"/boards/{args.board_id}/labels", {"fields": "name"})
    label_by_name = {lbl["name"]: lbl["id"] for lbl in labels if lbl.get("name")}

    # Get existing cards to check for duplicates
    existing_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    existing_by_name = {card["name"]: card for card in existing_cards}

    # Clear existing cards from both lists (move them to "Arquivar")
    arquivar_id = list_by_name.get("Arquivar")
    
    if not args.dry_run:
        for card in existing_cards:
            if card["idList"] in [study_week_id, study_today_id]:
                if arquivar_id:
                    client.request("PUT", f"/cards/{card['id']}", {"idList": arquivar_id})
                    print(f"[LIMPEZA] '{card['name']}' movido para Arquivar")
                    time.sleep(0.1)

    # Send Week 1 topics to "Estudar Esta Semana"
    print()
    print("=" * 50)
    print("ENVIANDO SEMANA 1 PARA 'Estudar Esta Semana'")
    print("=" * 50)
    
    for i, (name, discipline, file) in enumerate(WEEK1_TOPICS, 1):
        label_id = label_by_name.get(discipline, "")
        desc = card_description(name, discipline, file)

        if args.dry_run:
            print(f"{i}. {name} ({discipline})")
        else:
            new_card = client.request(
                "POST",
                "/cards",
                {
                    "idList": study_week_id,
                    "name": name,
                    "desc": desc,
                    "idLabels": label_id,
                },
            )
            checklist = client.request("POST", f"/cards/{new_card['id']}/checklists", {"name": "Objetivo"})
            checklist_id = checklist["id"]
            for item in CARD_CHECKLIST:
                client.request("POST", f"/checklists/{checklist_id}/checkItems", {"name": item, "checked": "false"})
            print(f"{i}. {name} [OK]")
            time.sleep(0.15)

    # Send today's topics to "Estudo Hoje"
    print()
    print("=" * 50)
    print("ENVIANDO HOJE PARA 'Estudo Hoje'")
    print("=" * 50)
    
    for i, (name, discipline, file) in enumerate(TODAY_TOPICS, 1):
        label_id = label_by_name.get(discipline, "")
        desc = card_description(name, discipline, file)

        if args.dry_run:
            print(f"{i}. {name} ({discipline})")
        else:
            new_card = client.request(
                "POST",
                "/cards",
                {
                    "idList": study_today_id,
                    "name": name,
                    "desc": desc,
                    "idLabels": label_id,
                },
            )
            checklist = client.request("POST", f"/cards/{new_card['id']}/checklists", {"name": "Objetivo"})
            checklist_id = checklist["id"]
            for item in CARD_CHECKLIST:
                client.request("POST", f"/checklists/{checklist_id}/checkItems", {"name": item, "checked": "false"})
            print(f"{i}. {name} [OK]")
            time.sleep(0.15)

    print()
    print("=" * 50)
    print("CONCLUIDO!")
    print(f"Semana 1: {len(WEEK1_TOPICS)} cards -> Estudar Esta Semana")
    print(f"Hoje: {len(TODAY_TOPICS)} cards -> Estudo Hoje")
    print("=" * 50)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())