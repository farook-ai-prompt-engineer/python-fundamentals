class Team:

    def __init__(self):
        self.members = ["Farook", "Rahman", "Ali"]

    def __len__(self):
        return len(self.members)


team = Team()

print(len(team))
