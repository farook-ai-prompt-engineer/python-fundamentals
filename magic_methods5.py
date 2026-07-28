class Team:

    def __init__(self):
        self.members = ["A", "B", "C", "D"]

    def __len__(self):
        return len(self.members)


team = Team()

print(len(team))
