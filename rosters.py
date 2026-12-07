"""Reading and writing roster.csv.

Format (unchanged): a header line, then one Python-list line per player:
    ['GABE', 'wyoming', 'yale', 'byu']
"""
import ast

from player import Player
from settings import ROSTER_FILE


def load_players(path=ROSTER_FILE):
    if not path.exists():
        return []
    players = []
    lines = path.read_text(encoding="utf-8").splitlines()[1:]  # skip header
    for line in lines:
        if line.strip():
            name, *teams = ast.literal_eval(line.strip())
            players.append(Player(name, teams))
    return players


def save_players(players, path=ROSTER_FILE):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("Team Name: Roster\n")
        for p in players:
            f.write(f"{[p.name] + p.roster}\n")
