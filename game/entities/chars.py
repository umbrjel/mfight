class Fighter:
    def __init__(self, name: str = "char", avatar: str = "c01av.jpeg") -> None:
        self.name = name
        self.avatar = avatar
        self.hp = 500


class Roster:
    def __init__(self, roster: dict[str, Fighter] = {}) -> None:
        self.roster = roster
        self.roster["Sub Zero"] = Fighter("Sub Zero", "c01av.jpeg")
        self.roster["Scorpion"] = Fighter("Scorpion", "c02av.jpeg")
        self.roster["Ermac"] = Fighter("Ermac", "c03av.jpg")

    def get_list(self):
        return list(self.roster.values())
