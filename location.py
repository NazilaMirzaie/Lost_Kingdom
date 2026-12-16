class Location:
    """Represents a place in the Lost Kingdom."""

    def __init__(self, name, description, challenge):
        self.name = name
        self.description = description
        self.challenge = challenge

    def display_location(self):
        print("\n==============================")
        print(f"Location: {self.name}")
        print(self.description)
        print(f"Challenge: {self.challenge}")
        print("==============================")

    def explore(self):
        print(f"\nYou are exploring {self.name}...")
        print(self.description)
