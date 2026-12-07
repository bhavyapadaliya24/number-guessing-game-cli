<div align="center">

# 🎯 Number Guessing Game CLI

**A Python command-line game — pick a difficulty, guess the secret number using hints, and beat your high score.**

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![No Dependencies](https://img.shields.io/badge/Dependencies-None-orange?style=flat-square)

</div>

---

## 📸 Preview

```
Welcome to the Number Guessing Game!
Good luck!

Choose Difficulty Level:
1. Easy (1-10)
2. Medium (1-50)
3. Hard (1-100)
Enter your choice (1-3): 2

You have 7 attempts.

Enter Number to Guess (1-50): 10
The number is bigger. Remaining tries: 6
You're far from the number.

Enter Number to Guess (1-50): 35
The number is smaller. Remaining tries: 5
You're close!

Enter Number to Guess (1-50): 31
You guessed the number 31 in 3 tries.
Your score: 16
Congratulations! You've set a new high score!
Current High Score: 16
```

---

## ✨ Features

- 🎚️ **Three difficulty levels** — Easy, Medium, and Hard, each with its own number range, attempt limit, and starting score
- 💡 **Proximity hints** — after each wrong guess, the game tells you if you're *very close*, *close*, or *far* from the number (based on the actual difference)
- 📉 **Score system** — every wrong guess deducts 2 points; score never goes below 0
- 🏆 **Persistent high score** — your best score is saved to `high_score.txt` and loaded automatically next session
- ✅ **Input validation** — handles non-numeric input, out-of-range guesses, and invalid menu choices without crashing
- 🔁 **Replay support** — choose to play another round after each game without restarting the program

---

## 🎮 Difficulty Levels

| Level | Range | Max Attempts | Starting Score |
|-------|-------|:------------:|:--------------:|
| 🟢 Easy | 1 – 10 | 5 | 10 |
| 🟡 Medium | 1 – 50 | 7 | 20 |
| 🔴 Hard | 1 – 100 | 10 | 30 |

> **Scoring:** Each wrong guess costs **2 points**. Score floor is **0**.  
> High score is saved in `high_score.txt` and persists between sessions.

---

## 📂 Project Structure

```
number-guessing-game-cli/
├── main.py          # All game logic
├── high_score.txt   # Auto-created on first high score
├── README.md        # Project documentation
└── LICENSE          # MIT License
```

---

## ⚙️ How It Works

The game is split into clean, single-responsibility functions:

| Function | What it does |
|---|---|
| `load_high_score()` | Reads `high_score.txt`; returns `0` if file doesn't exist |
| `choose_difficulty()` | Loops until a valid difficulty is chosen; returns range, attempts, and starting score |
| `get_hint(user_num, num)` | Returns a proximity hint based on the absolute difference between guesses |
| `play_round(end_range, max_tries, score)` | Runs one full game loop with validation, hints, and score tracking |
| `update_high_score(score, high_score)` | Saves new high score to file if current score beats it |
| `ask_play_again()` | Prompts replay with validated yes/no input |
| `main()` | Entry point — ties everything together in the game loop |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x — no third-party packages needed

### Run the game

```bash
# Clone the repository
git clone https://github.com/bhavyapadaliya24/number-guessing-game-cli.git

# Navigate into the project folder
cd number-guessing-game-cli

# Start playing
python main.py
```

---

## 🕹️ How to Play

1. Run `python main.py`
2. Choose a difficulty level (1, 2, or 3)
3. Guess a number within the displayed range
4. Use the hint after each wrong guess — *very close / close / far*
5. Guess correctly before attempts run out to keep your score
6. Beat your saved high score and optionally play again

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

Made by [Bhavya Padaliya](https://github.com/bhavyapadaliya24)

⭐ Star the repo if you enjoyed it!

</div>