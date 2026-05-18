#!/usr/bin/env python3
"""Move cards from a specific week to 'Estudar Esta Semana' in Trello."""

import argparse
import json
import os
import sys
import time
from pathlib import Path
from collections import defaultdict

API_BASE = "https://api.trello.com/1"
DEFAULT_BOARD_ID = "8pPcUIR6"

WEEKS_DATA = {
    1: [
        "Visita domiciliar",
        "Tipos e generos textuais",
        "Principios e diretrizes do SUS",
        "Sistema operacional Windows",
        "Gerenciamento de arquivos",
        "Acompanhamento de gestantes",
        "Aleitamento materno",
        "Logica proposicional",
        "Conectivos logicos",
        "PNAB",
        "Ortografia oficial",
        "Acentuacao grafica",
        "Dengue e arboviroses",
        "Doencas transmissiveis",
        "Word e Excel",
        "Hipertensao e diabetes",
        "Cuidados domiciliares",
        "Vigilancia em saude",
    ],
    2: [
        "Papel do ACS no SUS",
        "Acompanhamento de criancas",
        "Concordancia verbal e nominal",
        "Rede de Atencao a Saude",
        "Hardware e software",
        "Internet e navegacao",
        "Saude do idoso",
        "Alimentacao saudavel",
        "Tabelas-verdade",
        "Equivalencias logicas",
        "Vigilancia epidemiologica",
        "Coesao e coerencia textual",
        "Pontuacao",
        "Violencia domestica",
        "Perifericos",
        "Teclas de atalho",
        "Saude mental",
        "Vigilancia sanitaria",
    ],
    3: [
        "Papel do ACS no SUS",
        "Visita domiciliar",
        "Emprego da crase",
        "Figuras de linguagem",
        "Humanizacao do SUS",
        "Seguranca da informacao",
        "Virus e malware",
        "Crianca",
        "Aleitamento materno",
        "Diagramas logicos",
        "Analise combinatoria",
        "Politicas Nacionais de Saude",
        "Regencia verbal e nominal",
        "Significacao das palavras",
        "Armazenamento em nuvem",
        "Porcentagem aplicada a logica",
        "Vigilancia em saude",
        "Planejamento em saude",
    ],
    4: [
        "Cuidados domiciliares",
        "Visita domiciliar",
        "Colocacao pronominal",
        "Principios e diretrizes do SUS",
        "PNAB",
        "Rede de Atencao a Saude",
        "Sistema operacional Windows",
        "Internet e navegacao",
        "Word e Excel",
        "Crianca",
        "Gestante",
        "Idoso",
        "Sequencias e problemas",
        "Negacao de proposicoes",
        "Vigilancia epidemiologica",
        "Vigilancia sanitaria",
        "Planejamento em saude",
        "Acentuacao grafica",
        "Tipos e generos textuais",
        "Dengue e arboviroses",
        "Doencas transmissiveis",
        "Hardware e software",
        "Tabelas-verdade",
    ],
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
            elif "cards" in path:
                return []  # Will be fetched from real API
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
    parser = argparse.ArgumentParser(description="Move cards da semana para 'Estudar Esta Semana'.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--week", type=int, required=True, help="Número da semana (1-24).")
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

    week = args.week
    if week < 1 or week > 24:
        print(f"Erro: semana deve ser entre 1 e 24", file=sys.stderr)
        return 1

    topics = WEEKS_DATA.get(week, [])
    
    if not topics:
        print(f"Aviso: semana {week} não encontrada no mapeamento estático.")
        print("Tentando extrair do HTML...")
        topics = extract_from_html(week)
        
        if not topics:
            print(f"Erro: não foi possível extrair assuntos da semana {week}", file=sys.stderr)
            return 1

    # Get lists
    lists = client.request("GET", f"/boards/{args.board_id}/lists", {"fields": "name"})
    list_by_name = {lst["name"]: lst["id"] for lst in lists}

    target_list_id = list_by_name.get("Estudar Esta Semana")
    if not target_list_id:
        print(f"Erro: lista 'Estudar Esta Semana' nao encontrada.", file=sys.stderr)
        return 1

    # Get all cards
    all_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name,idList"})
    cards_by_name = {card["name"]: card for card in all_cards}

    print(f"=== SEMANA {week}: MOVENDO PARA 'Estudar Esta Semana' ===\n")
    print(f"Assuntos: {len(topics)}\n")

    moved = 0
    not_found = []
    already_there = []

    for topic in topics:
        if topic not in cards_by_name:
            not_found.append(topic)
            print(f"  ❌ {topic} - NAO ENCONTRADO")
            continue

        card = cards_by_name[topic]
        current_list_id = card.get("idList")

        if current_list_id == target_list_id:
            already_there.append(topic)
            print(f"  ⏭️  {topic} - ja esta na lista")
            continue

        if args.dry_run:
            print(f"  → {topic}")
        else:
            client.request("PUT", f"/cards/{card['id']}", {"idList": target_list_id})
            print(f"  ✅ {topic}")
            time.sleep(0.15)

        moved += 1

    print()
    print("=" * 50)
    print(f"Semana {week} - Movidos: {moved}/{len(topics)}")
    if not_found:
        print(f"Nao encontrados: {not_found}")
    if already_there:
        print(f"Ja estavam: {already_there}")
    print("=" * 50)

    return 0


def extract_from_html(week: int) -> list:
    """Extract topics from HTML if static mapping doesn't exist."""
    html_path = Path("Cronograma-Todas-Semanas-Impresso.html")
    if not html_path.exists():
        return []

    import re
    html = html_path.read_text(encoding="utf-8")
    
    week_pattern = rf'number:\s*{week},.*?goal:\s*"([^"]*)"'
    match = re.search(week_pattern, html, re.DOTALL)
    if not match:
        return []

    topics = []
    block_pattern = r'block\("([^"]+)",\s*"[^"]+",\s*"([^"]+)"'
    
    week_start = html.find(f"number: {week},")
    next_week = html.find("number: ", week_start + 1)
    
    if next_week == -1:
        week_html = html[week_start:]
    else:
        week_html = html[week_start:next_week]
    
    for m in re.finditer(block_pattern, week_html):
        discipline, subject = m.group(1), m.group(2)
        
        topic = normalize_topic(subject)
        if topic and topic not in topics:
            topics.append(topic)
    
    return topics


def normalize_topic(subject: str) -> str:
    """Map subject to Trello card name."""
    mapping = {
        "visita": "Visita domiciliar",
        "tipos": "Tipos e generos textuais",
        "gêneros": "Tipos e generos textuais",
        "interpretação": "Tipos e generos textuais",
        "SUS": "Principios e diretrizes do SUS",
        "princípios": "Principios e diretrizes do SUS",
        "Windows": "Sistema operacional Windows",
        "arquivos": "Gerenciamento de arquivos",
        "gestantes": "Acompanhamento de gestantes",
        "aleitamento": "Aleitamento materno",
        "lógica proposicional": "Logica proposicional",
        "conectivos": "Conectivos logicos",
        "PNAB": "PNAB",
        "ortografia": "Ortografia oficial",
        "acentuação": "Acentuacao grafica",
        "dengue": "Dengue e arboviroses",
        "transmissíveis": "Doencas transmissiveis",
        "Word": "Word e Excel",
        "Excel": "Word e Excel",
        "hipertensão": "Hipertensao e diabetes",
        "diabetes": "Hipertensao e diabetes",
        "cuidados": "Cuidados domiciliares",
        "vigilância": "Vigilancia em saude",
        "ACS": "Papel do ACS no SUS",
        "criança": "Acompanhamento de criancas",
        "crianca": "Acompanhamento de criancas",
        "concordância": "Concordancia verbal e nominal",
        "RAS": "Rede de Atencao a Saude",
        "hardware": "Hardware e software",
        "internet": "Internet e navegacao",
        "idoso": "Saude do idoso",
        "alimentação": "Alimentacao saudavel",
        "tabelas": "Tabelas-verdade",
        "equivalências": "Equivalencias logicas",
        "epidemiológica": "Vigilancia epidemiologica",
        "coesão": "Coesao e coherencia textual",
        "pontuação": "Pontuacao",
        "violência": "Violencia domestica",
        "periféricos": "Perifericos",
        "atalhos": "Teclas de atalho",
        "mental": "Saude mental",
        "sanitária": "Vigilancia sanitaria",
        "crase": "Emprego da crase",
        "figuras": "Figuras de linguagem",
        "humanização": "Humanizacao do SUS",
        "segurança": "Seguranca da informacao",
        "vírus": "Virus e malware",
        "diagramas": "Diagramas logicos",
        "combinatória": "Analise combinatoria",
        "políticas": "Politicas Nacionais de Saude",
        "regência": "Regencia verbal e nominal",
        "significação": "Significacao das palavras",
        "nuvem": "Armazenamento em nuvem",
        "porcentagem": "Porcentagem aplicada a logica",
        "planejamento": "Planejamento em saude",
        "colocação": "Colocacao pronominal",
        "sequências": "Sequencias e problemas",
        "negação": "Negacao de proposicoes",
    }
    
    subject_lower = subject.lower()
    for key, value in mapping.items():
        if key in subject_lower:
            return value
    
    return ""


if __name__ == "__main__":
    raise SystemExit(main())