class Player:
    """Stores the player's details and progress."""

    def __init__(self, player_id, name, character):
        self.__player_id = player_id
        self.__name = name
        self.__lives = 3
        self.character = character
        self.inventory = []
        self.experience = 0
        self.level = 1

    def get_name(self):
        return self.__name

    def get_lives(self):
        return self.__lives

    def lose_life(self):
        if self.__lives > 0:
            self.__lives -= 1
        print(f"Lives remaining: {self.__lives}")
        if self.__lives == 0:
            print("GAME OVER! You have lost all three lives.")
            return False
        return True

    def add_item(self, item):
        self.inventory.append(item)
        print(f"{item} was added to your inventory.")

    def view_inventory(self):
        print("\nYour inventory:")
        if not self.inventory:
            print("Your inventory is empty.")
        else:
            for item in self.inventory:
                print(f"- {item}")

    def gain_experience(self, points):
        self.experience += points
        print(f"You earned {points} experience points.")
        if self.experience >= self.level * 50:
            self.level += 1
            print(f"Congratulations! You reached level {self.level}.")

    def display_info(self):
        print(f"Player: {self.__name}")
        print(f"Lives: {self.__lives}/3")
        print(f"Level: {self.level}")
        print(f"Experience: {self.experience}")
        self.character.display_info()
