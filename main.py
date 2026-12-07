"""College basketball fantasy league, scored by weekly KenPom rank."""
from draft import load_draftable_teams, run_draft
from rosters import load_players, save_players
from settings import LeagueSettings, load_settings, save_settings
from standings import get_rankings, load_snapshots, score_snapshot, season_totals

MENU = """
How can I help you today?
  1 - Current standings
  2 - Weekly totals
  3 - Change a team on a roster
  4 - Start new league
  5 - Begin draft
  6 - Exit"""


def ask_int(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Please enter a whole number of at least {minimum}.")


def show_standings(players, snapshots):
    totals = season_totals(snapshots, players)
    ranks = get_rankings(totals)
    for name in sorted(totals, key=ranks.get):
        print(f"{ranks[name]}. {name}: {totals[name]:.2f} points")


def show_weekly(players, snapshots):
    for snap in snapshots:
        print(f"\n{snap.file_name}")
        for name, pts in score_snapshot(snap, players).items():
            print(f"  {name}: {pts:.2f}")


def change_roster(players):
    by_name = {p.name.lower(): p for p in players}
    player = by_name.get(input("Whose roster? ").strip().lower())
    if player is None:
        print("No such player.")
        return
    print("Current roster:", ", ".join(player.roster))
    old = input("Team to drop: ").strip().lower()
    new = input("Team to add: ").strip().lower()
    owned = {t.lower() for p in players for t in p.roster}
    if old not in [t.lower() for t in player.roster]:
        print("That team isn't on this roster.")
    elif new not in load_draftable_teams():
        print("That is not a draftable team.")
    elif new in owned:
        print("That team is already on a roster.")
    else:
        player.roster = [new if t.lower() == old else t for t in player.roster]
        save_players(players)
        print("Roster updated.")


def new_league():
    count = ask_int("How many players are in your league? ")
    names = [input(f"Name of player {i}? ").strip() for i in range(1, count + 1)]
    rounds = ask_int("How many teams will each player draft? ")
    settings = LeagueSettings(count, rounds, names)
    save_settings(settings)
    return settings


def main():
    settings = load_settings()
    players = load_players()
    snapshots = load_snapshots()
    if not snapshots:
        print("Note: no KenPom HTML files found in data/html/ yet.")

    while True:
        print(MENU)
        choice = input("> ").strip()
        if choice == "1":
            show_standings(players, snapshots)
        elif choice == "2":
            show_weekly(players, snapshots)
        elif choice == "3":
            change_roster(players)
        elif choice == "4":
            settings = new_league()
            print("League saved. Choose 5 to run the draft.")
        elif choice == "5":
            if settings is None:
                print("Create a league first (option 4).")
            else:
                players = run_draft(settings)
                save_players(players)
                print("\nDraft complete! Rosters saved.")
        elif choice == "6":
            break
        else:
            print("Please choose 1-6.")


if __name__ == "__main__":
    main()
