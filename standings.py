"""Scoring: each weekly KenPom snapshot awards points per rostered team."""
from kenpom import KenPom
from scoring import points_for_rank
from settings import HTML_DIR


def load_snapshots(folder=HTML_DIR):
    if not folder.exists():
        return []
    return [KenPom(f) for f in sorted(folder.glob("*.html"))]


def score_snapshot(snapshot, players):
    """Points each player earned from one snapshot."""
    return {
        p.name: sum(points_for_rank(snapshot.get_rank(t)) for t in p.roster)
        for p in players
    }


def season_totals(snapshots, players):
    totals = {p.name: 0.0 for p in players}
    for snap in snapshots:
        for name, pts in score_snapshot(snap, players).items():
            totals[name] += pts
    return totals


def get_rankings(totals):
    """1-based standings; tied scores share a rank."""
    return {n: 1 + sum(1 for v in totals.values() if v > s) for n, s in totals.items()}
