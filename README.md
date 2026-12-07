# College Basketball Fantasy League

A command-line fantasy league. Each player drafts college basketball teams in a snake draft,
and teams earn points each week based on their KenPom rank.

## Setup
```
pip install -r requirements.txt
python main.py
```
Requires Python 3.8+.

## Data
- `data/League_Settings.csv`, `data/roster.csv`, `data/draftable_teams.csv` - league data
- `data/html/` - save weekly KenPom pages here as `.html` files (not tracked in git)

## Files
| File | Purpose |
|---|---|
| `main.py` | Menu and program entry point |
| `draft.py` | Snake draft |
| `standings.py` | Scoring and rankings |
| `scoring.py` | Rank-to-points table |
| `kenpom.py` | Parses a saved KenPom page |
| `rosters.py`, `player.py`, `settings.py` | Data classes and file I/O |
