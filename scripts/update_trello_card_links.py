#!/usr/bin/env python3
"""Update Trello card descriptions with article and video links from the study schedule."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

from create_trello_study_board import TrelloClient, card_description, load_dotenv


DEFAULT_BOARD_ID = "8pPcUIR6"
DEFAULT_PLAN = "trello-estudos-acs.json"
DEFAULT_SCHEDULE = "Cronograma-Estudos-Porto-Calvo-Franciele.md"

LINK_RE = re.compile(r"- \*\*(?P<title>.+?)\*\*\n\s+- Artigo: (?P<article>.+?)\n\s+- Vídeo: (?P<video>.+?)(?=\n\n|- \*\*|---)", re.S)

CARD_TOPICS = {
    "Acentuacao grafica": ["Acentuação gráfica"],
    "Concordancia verbal e nominal": ["Concordância nominal", "Concordância verbal"],
    "Coesao e coerencia textual": ["Coerência textual", "Coesão textual"],
    "Emprego da crase": ["Emprego da crase"],
    "Figuras de linguagem": ["Figuras de linguagem"],
    "Ortografia oficial": ["Ortografia oficial"],
    "Pontuacao": ["Pontuação"],
    "Regencia verbal e nominal": ["Regência nominal", "Regência verbal"],
    "Significacao das palavras": ["Significação das palavras (sinônimos, antônimos e homônimos)"],
    "Tipos e generos textuais": ["Tipos e gêneros textuais", "Análise e interpretação de textos"],
    "Colocacao pronominal": ["Uso e colocação dos pronomes"],
    "Hardware e software": ["Conceitos básicos de hardware e software"],
    "Sistema operacional Windows": ["Sistema operacional Windows"],
    "Internet e navegacao": ["Internet e navegação em navegadores", "Correio eletrônico (e-mail)"],
    "Seguranca da informacao": ["Noções de segurança da informação", "Backup de dados"],
    "Word e Excel": [
        "Aplicativos de edição de texto",
        "Ferramentas de planilhas eletrônicas",
        "Formatação de documentos",
    ],
    "Perifericos": ["Uso de periféricos (impressora, scanner, teclado e mouse)"],
    "Armazenamento em nuvem": ["Armazenamento em nuvem"],
    "Virus e malware": ["Vírus e malware"],
    "Gerenciamento de arquivos": ["Uso de pastas e gerenciamento de arquivos"],
    "Teclas de atalho": ["Teclas de atalho"],
    "Logica proposicional": ["Lógica proposicional", "Estruturas lógicas"],
    "Conectivos logicos": ["Conectivos lógicos", "Proposições compostas"],
    "Tabelas-verdade": ["Tabelas-verdade", "Verdade e falsidade"],
    "Equivalencias logicas": ["Equivalências lógicas"],
    "Diagramas logicos": ["Diagramas lógicos", "Lógica de argumentação"],
    "Analise combinatoria": ["Análise combinatória"],
    "Porcentagem aplicada a logica": ["Porcentagem aplicada à lógica"],
    "Sequencias e problemas": ["Problemas com sequências"],
    "Negacao de proposicoes": ["Negação de proposições"],
    "Papel do ACS no SUS": [
        "Ações de educação em saúde na comunidade",
        "Promoção da saúde e qualidade de vida na comunidade",
        "Cadastro e atualização de dados das famílias da área",
    ],
    "Visita domiciliar": [
        "Acompanhamento domiciliar de famílias",
        "Avaliação de condições de risco em domicílios",
        "Registro e acompanhamento das visitas domiciliares",
    ],
    "Acompanhamento de gestantes": ["Acompanhamento de gestantes na comunidade"],
    "Acompanhamento de criancas": [
        "Acompanhamento do crescimento e desenvolvimento infantil",
        "Atenção à saúde da criança, da mulher e do idoso",
    ],
    "Hipertensao e diabetes": ["Acompanhamento de hipertensos e diabéticos"],
    "Saude do idoso": ["Atenção à saúde da criança, da mulher e do idoso"],
    "Aleitamento materno": ["Aleitamento materno e orientação às mães"],
    "Vigilancia em saude": [
        "Vigilância em saúde na comunidade",
        "Identificação de situações de risco em saúde na comunidade",
        "Identificação de sinais e sintomas de doenças comuns",
    ],
    "Dengue e arboviroses": ["Prevenção da dengue e outras arboviroses"],
    "Violencia domestica": ["Reconhecimento de sinais de violência doméstica"],
    "Saude mental": ["Políticas nacionais de saúde prioritárias (saúde mental, mulher, criança e idoso)"],
    "Alimentacao saudavel": [
        "Orientação sobre alimentação saudável, higiene pessoal e ambiental",
        "Promoção da atividade física e hábitos saudáveis",
    ],
    "Doencas transmissiveis": [
        "Orientação sobre prevenção de doenças transmissíveis e saúde materno-infantil",
        "Prevenção de doenças respiratórias e controle de parasitoses",
        "Controle e prevenção de doenças crônicas e infecciosas",
    ],
    "Cuidados domiciliares": ["Cuidados básicos de saúde no domicílio"],
    "Principios e diretrizes do SUS": [
        "Sistema Único de Saúde (SUS): princípios, diretrizes e organização"
    ],
    "PNAB": ["Política Nacional de Atenção Básica (PNAB)"],
    "Rede de Atencao a Saude": ["Rede de Atenção à Saúde (RAS) e regionalização"],
    "Vigilancia epidemiologica": [
        "Vigilância em saúde: epidemiológica, sanitária, ambiental e saúde do trabalhador"
    ],
    "Vigilancia sanitaria": [
        "Vigilância em saúde: epidemiológica, sanitária, ambiental e saúde do trabalhador"
    ],
    "Humanizacao do SUS": ["Humanização do atendimento no SUS (Política Nacional de Humanização)"],
    "Politicas Nacionais de Saude": [
        "Políticas nacionais de saúde prioritárias (saúde mental, mulher, criança e idoso)"
    ],
    "Planejamento em saude": [
        "Planejamento em saúde: Plano Municipal de Saúde, PAS e RAG",
        "Planejamento e gestão integrada das ações de saúde",
    ],
}


def parse_schedule(path: Path) -> dict[str, dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    resources: dict[str, dict[str, str]] = {}
    for match in LINK_RE.finditer(text):
        title = match.group("title").strip()
        resources[title] = {
            "article": match.group("article").strip(),
            "video": match.group("video").strip(),
        }
    return resources


def card_description_with_links(card: dict[str, Any], resources: list[dict[str, str]]) -> str:
    lines = card_description(card).splitlines()
    output: list[str] = []
    inserted = False

    for line in lines:
        output.append(line)
        if line.startswith("Arquivo no Obsidian:") and not inserted:
            for item in resources:
                output.append(f"Artigo: {item['article']}")
                output.append(f"Vídeo: {item['video']}")
            inserted = True

    return "\n".join(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Atualiza cards do Trello com links de artigo e video.")
    parser.add_argument("--board-id", default=DEFAULT_BOARD_ID, help="ID do quadro Trello.")
    parser.add_argument("--plan", default=DEFAULT_PLAN, help="Caminho do JSON do plano.")
    parser.add_argument("--schedule", default=DEFAULT_SCHEDULE, help="Caminho do cronograma markdown.")
    parser.add_argument("--dry-run", action="store_true", help="Mostra cards que seriam atualizados.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    load_dotenv(root / ".env")

    plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
    schedule_links = parse_schedule(Path(args.schedule))

    missing_topics = sorted({topic for topics in CARD_TOPICS.values() for topic in topics if topic not in schedule_links})
    if missing_topics:
        print("Erro: topicos nao encontrados no cronograma:", file=sys.stderr)
        for topic in missing_topics:
            print(f"- {topic}", file=sys.stderr)
        return 1

    cards_by_name = {card["name"]: card for card in plan["cards"]}
    missing_cards = sorted(set(cards_by_name) - set(CARD_TOPICS))
    if missing_cards:
        print("Erro: cards sem mapeamento de links:", file=sys.stderr)
        for card_name in missing_cards:
            print(f"- {card_name}", file=sys.stderr)
        return 1

    key = os.environ.get("TRELLO_KEY")
    token = os.environ.get("TRELLO_TOKEN")
    if not args.dry_run and (not key or not token):
        print("Erro: defina TRELLO_KEY e TRELLO_TOKEN no ambiente ou em um arquivo .env.", file=sys.stderr)
        return 1

    client = TrelloClient(key or "dry-key", token or "dry-token", dry_run=args.dry_run)
    trello_by_name: dict[str, str] = {}
    if not args.dry_run:
        trello_cards = client.request("GET", f"/boards/{args.board_id}/cards", {"fields": "name"})
        trello_by_name = {card["name"]: card["id"] for card in trello_cards}
        missing_trello = sorted(set(cards_by_name) - set(trello_by_name))
        if missing_trello:
            print("Erro: cards nao encontrados no quadro Trello:", file=sys.stderr)
            for card_name in missing_trello:
                print(f"- {card_name}", file=sys.stderr)
            return 1

    updated = 0
    for card_name, card in cards_by_name.items():
        resources = [schedule_links[topic] for topic in CARD_TOPICS[card_name]]
        desc = card_description_with_links(card, resources)
        if args.dry_run:
            print(f"[dry-run] Atualizaria card: {card_name}")
        else:
            client.request("PUT", f"/cards/{trello_by_name[card_name]}", {"desc": desc})
            time.sleep(0.1)
        updated += 1

    print(f"Cards atualizados: {updated}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
