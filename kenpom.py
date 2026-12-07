"""Reads one saved KenPom HTML page into a team -> row lookup."""
from pathlib import Path

from bs4 import BeautifulSoup


class KenPom:
    def __init__(self, path):
        self.path = Path(path)
        self.file_name = self.path.stem
        self.data = self._read_rows()
        # First occurrence of each team name wins
        self._by_team = {}
        for row in self.data:
            if len(row) > 1:
                self._by_team.setdefault(row[1].strip().upper(), row)

    def _read_rows(self):
        soup = BeautifulSoup(self.path.read_text(encoding="utf-8"), "html.parser")
        rows = []
        for tr in soup.select("table tr"):
            cells = [td.get_text() for td in tr.find_all("td")]
            if cells:
                rows.append(cells)
        return rows

    def get_team_data(self, team):
        return self._by_team.get(team.strip().upper())

    def get_rank(self, team):
        """KenPom rank as an int, or None if the team isn't on this page."""
        row = self.get_team_data(team)
        if row is None:
            return None
        try:
            return int(row[0].strip())
        except ValueError:
            return None

    def __repr__(self):
        return f"KenPom({self.file_name!r})"
