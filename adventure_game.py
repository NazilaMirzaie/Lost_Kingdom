from character import Warrior, Wizard, Archer
from player import Player
from location import Location
from mission import Mission


class AdventureGame:
    """Controls the Lost Kingdom adventure."""

    def __init__(self):
        self.player = None
        self.locations = []
        self.missions = []
        self.game_over = False

    @staticmethod
    def get_choice(minimum, maximum):
        while True:
            try:
                choice = int(input(f"\nEnter your choice ({minimum}-{maximum}): "))
                if minimum <= choice <= maximum:
                    return choice
                print(f"Please enter a number from {minimum} to {maximum}.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def setup_game(self):
        print("\n================================")
        print("       THE LOST KINGDOM")
        print("================================")
        name = input("Enter your name: ").strip()
        while not name:
            name = input("Your name cannot be empty. Enter your name: ").strip()

        print("\nChoose your character:")
        print("1. Warrior")
        print("2. Wizard")
        print("3. Archer")
        choice = self.get_choice(1, 3)

        if choice == 1:
            character = Warrior()
        elif choice == 2:
            character = Wizard()
        else:
            character = Archer()

        self.player = Player(1, name, character)

        self.locations = [
            Location("Dark Forest",
                     "A mysterious forest full of hidden paths.",
                     "Forest Guardian"),
            Location("Ancient Castle",
                     "An old castle hiding an important secret.",
                     "Castle Guardian"),
            Location("Lost Kingdom",
                     "The final place where the kingdom's future will be decided.",
                     "Final Guardian")
        ]

        self.missions = [
            Mission("Explore the Forest",
                    "Find your way through the dark forest.", 20),
            Mission("Enter the Castle",
                    "Discover the secret of the ancient castle.", 30),
            Mission("Save the Kingdom",
                    "Complete the final challenge.", 50)
        ]

        print(f"\nWelcome, {self.player.get_name()}!")
        print("You have exactly 3 lives. Be careful!")

    def show_status(self):
        print("\n========== PLAYER STATUS ==========")
        self.player.display_info()
        self.player.view_inventory()
        print("===================================")

    def play_challenge(self, location, mission):
        location.display_location()
        mission.display_mission()

        print("\nA challenge is waiting for you!")
        print("1. Fight")
        print("2. Run away")
        choice = self.get_choice(1, 2)

        if choice == 2:
            print("\nYou left the challenge and lost one life.")
            self.player.lose_life()
            if self.player.get_lives() == 0:
                self.game_over = True
            return

        print("\nYour character:")
        self.player.character.display_info()
        print("\nChoose your action:")
        print("1. Attack")
        print("2. Defend")
        action = self.get_choice(1, 2)

        if action == 1:
            print("\nYou faced the guardian bravely!")
            damage = self.player.character.attack()
            print(f"Your attack power: {damage}")
            print("Challenge completed!")
            mission.complete_mission()
            self.player.gain_experience(mission.reward)
            self.player.add_item(f"{location.name} reward")
        else:
            print("\nYou could not complete the challenge.")
            print("You lost one life.")
            self.player.lose_life()
            if self.player.get_lives() == 0:
                self.game_over = True

    def start_game(self):
        self.setup_game()

        for location, mission in zip(self.locations, self.missions):
            if self.game_over or self.player.get_lives() == 0:
                break
            self.play_challenge(location, mission)

        print("\n================================")
        if self.player.get_lives() == 0:
            print("GAME OVER")
            print("You lost all your 3 lives.")
            print("Your adventure has ended.")
        elif all(mission.completed for mission in self.missions):
            print("CONGRATULATIONS!")
            print("You saved the Lost Kingdom!")
            print("YOU WIN!")
        else:
            print("Your adventure ended before all missions were completed.")
        print("================================")
        self.show_status()
