class Mission:
    """Stores a mission and whether it has been completed."""

    def __init__(self, title, description, reward):
        self.title = title
        self.description = description
        self.reward = reward
        self.completed = False

    def display_mission(self):
        status = "Completed" if self.completed else "Not completed"
        print(f"\nMission: {self.title}")
        print(f"Description: {self.description}")
        print(f"Reward: {self.reward} XP")
        print(f"Status: {status}")

    def complete_mission(self):
        if not self.completed:
            self.completed = True
            print(f"\nMission completed: {self.title}!")
            print(f"You earned {self.reward} experience points.")
