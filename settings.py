"""League settings and file locations."""
import ast
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
HTML_DIR = DATA_DIR / "html"          # KenPom HTML snapshots (not committed to git)
SETTINGS_FILE = DATA_DIR / "League_Settings.csv"
ROSTER_FILE = DATA_DIR / "roster.csv"
DRAFTABLE_FILE = DATA_DIR / "draftable_teams.csv"


@dataclass
class LeagueSettings:
    player_count: int
    drafted_count: int
    player_names: list


def load_settings(path=SETTINGS_FILE):
    """Return LeagueSettings, or None if no league has been created yet."""
    path = Path(path)
    if not path.exists():
        return None
    count, rounds, names = ast.literal_eval(path.read_text(encoding="utf-8").strip())
    return LeagueSettings(int(count), int(rounds), [str(n) for n in names])


def save_settings(settings, path=SETTINGS_FILE):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = [settings.player_count, settings.drafted_count, settings.player_names]
    path.write_text(repr(data), encoding="utf-8")
