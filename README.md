# 🐍 Python Quiz Game

A terminal-based quiz game built with **pure Python** — no external libraries needed. Designed to test and reinforce core Python concepts through an interactive, timed quiz experience.

> Built as part of my **Python for Data Analytics** learning journey.

---

## 🎮 Features

| Feature | Description |
|---|---|
| ⏱ **Countdown Timer** | Each question has a time limit that varies by difficulty |
| 💡 **Hints System** | Use limited hints when you're stuck |
| ⚡ **Speed Bonus** | Answer fast and earn extra points |
| 🏆 **Leaderboard** | Tracks and ranks all players by score |
| 🎯 **Difficulty Levels** | Easy, Medium, and Hard modes |
| 📌 **Weak Topic Tracker** | Shows which topics you need to review after the game |

---

## 🧠 Topics Covered

The quiz covers all fundamental Python concepts:

- ✅ Variables & Data Types
- ✅ Type Casting
- ✅ Operators
- ✅ Conditional Statements
- ✅ Loops (`for`, `while`, `break`, `continue`)
- ✅ Lists (indexing, slicing, methods)
- ✅ Tuples (immutability, iteration)
- ✅ Dictionaries (keys, values, iteration)
- ✅ Sets (uniqueness, methods)

---

## 🚀 How to Run

### Requirements
- Python 3.x (no external packages needed)

### Steps

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/python-quiz-game.git
```

2. Navigate to the folder:
```bash
cd python-quiz-game
```

3. Run the game:
```bash
python Quiz.py
```

---

## 🕹 How to Play

1. Launch the game and enter your name
2. Choose a difficulty level:
   - **Easy** — 10 questions | 30 sec each | 3 hints
   - **Medium** — 12 questions | 20 sec each | 2 hints
   - **Hard** — 15 questions | 12 sec each | 1 hint
3. Answer each question by typing `A`, `B`, `C`, or `D`
4. Type `H` to use a hint, or `Q` to quit
5. Earn bonus points for fast answers
6. View your score, grade, and weak topics at the end

---

## 📊 Scoring System

| Action | Points |
|---|---|
| Correct answer | +10 pts |
| Speed bonus (based on time left) | up to +5 pts |
| Wrong answer | 0 pts |
| Time expired | 0 pts |

### Grades

| Accuracy | Grade |
|---|---|
| 90% and above | 🏆 S — Python Master! |
| 70% – 89% | 🎯 A — Great job! |
| 50% – 69% | 📚 B — Keep practicing! |
| Below 50% | 💪 C — Don't give up! |

---

## 🗂 Project Structure

```
python-quiz-game/
│
├── Quiz.py        # Main game file
└── README.md      # Project documentation
```

---

## 💡 Python Concepts Used in the Code

```python
# List of Dictionaries — question bank
QUESTIONS = [ { "topic": "...", "options": (...), ... } ]

# Tuple — fixed answer choices per question
"options": ("int", "str", "float", "bool")

# Set — automatically tracks unique weak topics
topics_wrong = set()
topics_wrong.add(question["topic"])

# Dictionary — maps difficulty choice to settings
settings = { "1": (10, 30, 3), "2": (12, 20, 2), "3": (15, 12, 1) }

# Loop + enumerate — iterate questions with index
for q_num, question in enumerate(selected, start=1):

# Threading — countdown timer runs in background
self._thread = threading.Thread(target=self._run, daemon=True)
```

---

## 👩‍💻 Author

**Kashaf**
Learning Python for Data Analytics 🚀

---

## 📄 License

This project is open source and free to use for learning purposes.
