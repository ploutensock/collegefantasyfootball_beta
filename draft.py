"""Snake draft."""
import difflib
import random

from player import Player
from settings import DRAFTABLE_FILE


def load_draftable_teams(path=DRAFTABLE_FILE):
    lines = path.read_text(encoding="utf-8").splitlines()
    return [line.strip().lower() for line in lines if line.strip()]


def snake_order(names, rounds):
    """One list of names per round, reversing every other round."""
    base = random.sample(names, k=len(names))
    return [base if r % 2 == 0 else base[::-1] for r in range(rounds)]


def prompt_pick(name, available, taken):
    while True:
        choice = input(f"{name}, your pick (or 'list' to see teams): ").strip().lower()
        if choice == "list":
            print(", ".join(available))
        elif choice in available:
            return choice
        elif choice in taken:
            print("That team has already been drafted.")
        else:
            close = difflib.get_close_matches(choice, available, n=3)
            hint = f" Did you mean: {', '.join(close)}?" if close else ""
            print(f"'{choice}' is not a draftable team.{hint}")


def run_draft(settings):
    """Run the draft interactively and return a list of Players."""
    available = load_draftable_teams()
    rosters = {name: [] for name in settings.player_names}
    taken = set()

    for rnd, order in enumerate(snake_order(settings.player_names, settings.drafted_count), 1):
        print(f"\n--- Round {rnd}: {', '.join(order)} ---")
        for name in order:
            pick = prompt_pick(name, available, taken)
            available.remove(pick)
            taken.add(pick)
            rosters[name].append(pick)
            print(f"{name} drafted {pick}")

    return [Player(name, teams) for name, teams in rosters.items()]
