class Character:
    """Base class for all playable characters."""

    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def attack(self):
        return self.attack_power

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)

    def display_info(self):
        print(f"Character: {self.name}")
        print(f"Health: {self.health}")
        print(f"Attack power: {self.attack_power}")


class Warrior(Character):
    def __init__(self, name="Warrior", health=100, attack_power=20):
        super().__init__(name, health, attack_power)

    def attack(self):
        print("The Warrior uses a powerful sword strike!")
        return self.attack_power + 5

    def display_info(self):
        print("Class: Warrior")
        super().display_info()


class Wizard(Character):
    def __init__(self, name="Wizard", health=80, attack_power=25):
        super().__init__(name, health, attack_power)

    def attack(self):
        print("The Wizard casts a magical spell!")
        return self.attack_power + 8

    def display_info(self):
        print("Class: Wizard")
        super().display_info()


class Archer(Character):
    def __init__(self, name="Archer", health=90, attack_power=22):
        super().__init__(name, health, attack_power)

    def attack(self):
        print("The Archer fires a precise arrow!")
        return self.attack_power + 6

    def display_info(self):
        print("Class: Archer")
        super().display_info()
