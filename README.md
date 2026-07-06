# 🐍 Snake Water Gun Game

A simple terminal-based Snake Water Gun game built using Python. This project allows a user to play against the computer, keeps track of the score, validates user input, and offers the option to play multiple rounds.

---

##  Features

- 🎮 Play Snake Water Gun against the computer
- 🎲 Random computer choice using the `random` module
- 🏆 Score tracking for both player and computer
- ✅ Input validation (accepts only 1, 2, or 3)
- 🔁 Play multiple rounds without restarting the program
- 💻 Simple command-line interface

---

##  Technologies Used

- Python 3
- `random` module

---

##  Python Concepts Used

- Variables
- Data Types
- User Input (`input()`)
- Conditional Statements (`if`, `elif`, `else`)
- `while` Loop
- Functions
- Dictionary
- `break` and `continue`
- Random Number Generation

---

##  Game Rules

| Player | Computer | Result |
|---------|----------|--------|
| Snake 🐍 | Water 💧 | Player Wins |
| Water 💧 | Gun 🔫 | Player Wins |
| Gun 🔫 | Snake 🐍 | Player Wins |
| Same Choice | Same Choice | Draw |
| All Other Cases | - | Computer Wins |

---

##  How to Run

1. Clone this repository

```bash
git clone https://github.com/kulsum111-el/snake-water-gun-game.git
```

2. Navigate to the project folder

```bash
cd snake-water-gun-game
```

3. Run the program

```bash
python snake_water_gun.py
```

---

##  Sample Output

```
---------------- SNAKE WATER GUN GAME ----------------

Enter Your Choice:
1. Snake
2. Water
3. Gun

Player chose: Snake
Computer chose: Water

Player won!

Score of Player : 1
Score of Computer : 0

Do You Want to Play Again?
1. Yes
2. No
```

---

##  Project Structure

```
snake-water-gun-game/
│
├── snake_water_gun.py
└── README.md
```

---

##  Future Improvements

- Add emojis to improve the user interface
- Improve score display
- Use a dictionary to simplify the game logic
- Handle non-numeric input using exception handling
- Add difficulty levels or game statistics

---

##  Author

**Khan Kulsum**

GitHub: https://github.com/kulsum111-el

---

⭐ If you like this project, consider giving it a star!
