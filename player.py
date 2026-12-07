class Player:
    def __init__(self, name, roster):
        self.name = name
        self.roster = [str(team).strip() for team in roster]

    @property
    def roster_count(self):
        return len(self.roster)

    @property
    def roster_dict(self):
        return {i: team for i, team in enumerate(self.roster, start=1)}

    def __repr__(self):
        return f"Player({self.name!r}, {self.roster!r})"
