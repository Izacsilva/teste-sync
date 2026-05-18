#!/usr/bin/env python3
"""Trello Study Manager - Skill entry point for OpenCode.

Usage:
    python trello-skill.py semana <N>     # Move cards of week N to "Estudar Esta Semana"
    python trello-skill.py hoje            # Move today's cards to "Estudo Hoje"
    python trello-skill.py mover <cards> --para <lista>  # Move specific cards to a list

Examples:
    python trello-skill.py semana 2
    python trello-skill.py hoje
    python trello-skill.py mover Visita domiciliar,PNAB --para Revisão
"""

import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from scripts.move_week_to_study_list import main as week_main
from scripts.move_today_to_study_now import main as today_main
from scripts.move_cards_to_list import main as move_main


def parse_args(args: list) -> tuple:
    """Parse arguments and determine command."""
    if not args:
        return "help", []
    
    cmd = args[0].lower()
    
    if cmd in ["semana", "week"]:
        if len(args) < 2:
            print("Erro: specify week number. Ex: semana 2")
            return "error", []
        try:
            week = int(args[1])
            return "week", [f"--week={week}"]
        except ValueError:
            print("Erro: week must be a number")
            return "error", []
    
    elif cmd in ["hoje", "today"]:
        return "today", []
    
    elif cmd in ["mover", "move"]:
        return "move", args[1:]
    
    elif cmd in ["help", "--help", "-h"]:
        return "help", []
    
    else:
        print(f"Comando desconhecido: {cmd}")
        return "help", []


def main():
    args = sys.argv[1:]
    
    if not args:
        print(__doc__)
        return 0
    
    cmd, remaining = parse_args(args)
    
    if cmd == "help":
        print(__doc__)
        return 0
    
    if cmd == "error":
        return 1
    
    if cmd == "week":
        week_arg = remaining[0] if remaining else "--week=1"
        sys.argv = ["move_week_to_study_list.py", week_arg]
        return week_main()
    
    if cmd == "today":
        sys.argv = ["move_today_to_study_now.py"]
        return today_main()
    
    if cmd == "move":
        card_list = []
        target_list = None
        
        for arg in remaining:
            if arg.startswith("--para="):
                target_list = arg.replace("--para=", "").strip()
            elif "--para" in arg:
                idx = remaining.index(arg)
                target_list = remaining[idx + 1] if idx + 1 < len(remaining) else None
                remaining = remaining[:idx] + remaining[idx+2:]
                break
        
        if remaining:
            card_list = ",".join(remaining)
        
        if not target_list:
            print("Erro: specify --para <lista>")
            return 1
        
        sys.argv = ["move_cards_to_list.py", f"--list={target_list}", f"--cards={card_list}"]
        return move_main()
    
    return 0


if __name__ == "__main__":
    raise SystemExit(main())