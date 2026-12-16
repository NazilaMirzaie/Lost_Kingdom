# THE LOST KINGDOM
## Python Adventure Game

### 1. Project Description
The Lost Kingdom is a terminal-based adventure game developed using Python and Object-Oriented Programming (OOP).

The player explores a mysterious kingdom, completes missions, and faces challenges in different locations. The goal is to complete all missions and save the kingdom.

### 2. Main Features
- Choose one of three characters: Warrior, Wizard, or Archer.
- Explore different locations.
- Complete missions and earn experience points.
- Collect rewards in the inventory.
- View player information and progress.
- Use a three-life system.
- The game ends when the player loses all three lives.

### 3. Game Rules
1. The player starts with exactly 3 lives.
2. The player chooses one character at the beginning.
3. Running away from a challenge costs one life.
4. Choosing to defend instead of attack costs one life.
5. When the player's lives reach zero, the game ends.
6. Completing all missions means the player wins.

### 4. Project Structure

```text
Lost_Kingdom/
├── character.py
├── player.py
├── location.py
├── mission.py
├── adventure_game.py
├── main.py
└── README.md
```

### 5. File Descriptions
- **character.py:** Defines the base Character class and the Warrior, Wizard, and Archer subclasses.
- **player.py:** Manages the player's name, private ID, lives, inventory, experience, and level.
- **location.py:** Defines the locations the player can explore.
- **mission.py:** Stores missions, rewards, and completion status.
- **adventure_game.py:** Controls the game, challenges, missions, and three-life system.
- **main.py:** Starts the game.

### 6. OOP Concepts Used
- **Classes and Objects:** Used to represent characters, players, locations, and missions.
- **Encapsulation:** Player ID, name, and lives are stored as private attributes.
- **Inheritance:** Warrior, Wizard, and Archer inherit from Character.
- **Method Overriding:** Character subclasses override attack() and display_info().
- **Lists:** Used to store locations, missions, and inventory items.

### 7. Requirements
- Python 3.x
- Visual Studio Code or another Python editor

### 8. How to Run
1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run:

```bash
python main.py
```

### 9. Winning and Losing
- **You win:** Complete all three missions.
- **Game over:** Lose all three lives.

### 10. Conclusion
The Lost Kingdom is a beginner-friendly Python project that demonstrates object-oriented programming concepts and basic terminal game development.
