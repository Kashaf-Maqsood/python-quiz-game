import time
import threading
import os

print("Welcome to the Quiz Game")


# QUESTION BANK  (List of Dictionaries)
# Each question is a dictionary with:
#   "topic"    -> str
#   "question" -> str
#   "options"  -> tuple (fixed choices, so we use tuple)
#   "answer"   -> int  (index of correct option, 0-based)
#   "hint"     -> str
#   "points"   -> int
QUESTIONS = [
    {
        "topic": "Variables & Data Types",
        "question": "What is the data type of the value: 3.14?",
        "options": ("int", "str", "float", "bool"),
        "answer": 2,
        "hint": "This type holds decimal numbers.",
        "points": 10
    },
    {
        "topic": "Variables & Data Types",
        "question": "Which of these is a valid Python variable name?",
        "options": ("2name", "_my_var", "my-var", "class"),
        "answer": 1,
        "hint": "Variable names can start with a letter or underscore.",
        "points": 10
    },
    {
        "topic": "Type Casting",
        "question": "What does int('42') return?",
        "options": ("'42'", "42", "42.0", "Error"),
        "answer": 1,
        "hint": "int() converts a string to a whole number.",
        "points": 10
    },
    {
        "topic": "operators",
        "question": "What is the result of 10 % 3?",
        "options": ("3", "1", "0.33", "3.33"),
        "answer":1,
        "hint": "% gives the remainder after division.",
        "points": 10
    },
{
        "topic": "Conditionals",
        "question": "What prints? x = 5 → if x > 3: print('A') elif x > 1: print('B')",
        "options": ("B", "A", "AB", "Nothing"),
        "answer": 1,
        "hint": "Python checks conditions top to bottom and stops at the first True.",
        "points": 10
    },
    {
        "topic": "Loops",
        "question": "How many times does this run? → for i in range(2, 8, 2):",
        "options": ("2", "4", "3", "6"),
        "answer": 2,
        "hint": "range(start, stop, step) — count how many steps fit.",
        "points": 10
    },
    {
        "topic": "Loops",
        "question": "Which statement immediately exits a loop?",
        "options": ("continue", "pass", "break", "exit"),
        "answer": 2,
        "hint": "One skips an iteration, the other exits the loop entirely.",
        "points": 10
    },
    {
        "topic": "Lists",
        "question": "What is the output? → lst = [10, 20, 30]; print(lst[-1])",
        "options": ("10", "20", "30", "Error"),
        "answer": 2,
        "hint": "Negative indexing starts from the end of the list.",
        "points": 10
    },
    {
        "topic": "Lists",
        "question": "What does lst = [1,2,3]; lst.append(4) produce?",
        "options": ("[4,1,2,3]", "[1,2,3,4]", "[1,2,4,3]", "Error"),
        "answer": 1,
        "hint": "append() adds an item to the END of the list.",
        "points": 10
    },
    {
        "topic": "Tuples",
        "question": "Which of these is a tuple?",
        "options": ("[1, 2, 3]", "{1, 2, 3}", "(1, 2, 3)", "{1: 'a'}"),
        "answer": 2,
        "hint": "Tuples use round brackets.",
        "points": 10
    },
    {
        "topic": "Tuples",
        "question": "What happens if you try to change a value inside a tuple?",
        "options": ("It updates silently", "TypeError is raised", "It creates a new tuple", "Nothing happens"),
        "answer": 1,
        "hint": "Tuples are immutable — they cannot be changed after creation.",
        "points": 10
    },
    {
        "topic": "Dictionaries",
        "question": "How do you access the value for key 'age' in: person = {'name': 'Ali', 'age': 25}?",
        "options": ("person.age", "person('age')", "person['age']", "person->age"),
        "answer": 2,
        "hint": "Use square brackets with the key name as a string.",
        "points": 10
    },
    {
        "topic": "Dictionaries",
        "question": "Which method returns all keys of a dictionary?",
        "options": (".values()", ".items()", ".keys()", ".get()"),
        "answer": 2,
        "hint": "There's a method named exactly after what you want.",
        "points": 10
    },
    {
        "topic": "Sets",
        "question": "What is the output? → s = {1, 2, 2, 3, 3}; print(len(s))",
        "options": ("5", "4", "3", "2"),
        "answer": 2,
        "hint": "Sets automatically remove duplicate values.",
        "points": 10
    },
    {
        "topic": "Sets",
        "question": "Which of these is a set?",
        "options": ("(1, 2, 3)", "[1, 2, 3]", "{1: 'a', 2: 'b'}", "{1, 2, 3}"),
        "answer": 3,
        "hint": "Sets use curly braces but have NO key-value pairs.",
        "points": 10
    },

]


# LEADERBOARD  (stored as a list of tuples)
# Each entry: (name, score, total_questions)
leaderboard = []

# TIMER CLASS
# Runs a countdown in a background thread.
# Sets self.expired = True when time runs out.

class CountdownTimer:
    def __init__(self, seconds):
        self.total = seconds
        self.remaining = seconds
        self.expired = False
        self.running = False
        self._thread = None

    def start(self):
        self.running = True
        self.expired = False
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self):
        while self.remaining > 0 and self.running:
            time.sleep(1)
            self.remaining -= 1
        if self.remaining == 0:
            self.expired = True

    def stop(self):
        self.running = False

    def seconds_left(self):
        return self.remaining

# HELPER FUNCTIONS
def clear_screen():
    """Clear the terminal for a clean look."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    """Print a stylish banner at the top."""
    print("=" * 55)
    print("         🐍  PYTHON QUIZ GAME  🐍")
    print("     Variables | Loops | Lists | Dicts | Sets")
    print("=" * 55)


def print_divider():
    print("-" * 55)


def show_leaderboard():
    """Display the leaderboard — sorted by score (highest first)."""
    print_divider()
    print("🏆  LEADERBOARD")
    print_divider()

    if not leaderboard:
        print("  No scores yet. Be the first to play!")
    else:
        # Sort leaderboard by score descending
        sorted_board = sorted(leaderboard, key=lambda x: x[1], reverse=True)

        medals = ["🥇", "🥈", "🥉"]

        for i, (name, score, total) in enumerate(sorted_board):
            medal = medals[i] if i < 3 else f" {i + 1}."
            percentage = (score / (total * 10)) * 100
            print(f"  {medal}  {name:<15}  Score: {score:>3}   ({percentage:.0f}%)")

    print_divider()


def get_player_name():
    """Ask for the player's name with basic validation."""
    while True:
        name = input("\n  Enter your name: ").strip()
        if name:
            return name
        print("  ⚠  Name cannot be empty. Try again.")


def choose_difficulty():
    """
    Let player pick difficulty.
    Returns: (num_questions, time_per_question, hints_allowed)
    """
    print("\n  Choose difficulty:")
    print("  [1] Easy    — 10 questions | 30 sec each | 3 hints")
    print("  [2] Medium  — 12 questions | 20 sec each | 2 hints")
    print("  [3] Hard    — 15 questions | 12 sec each | 1 hint")

    # Use a dictionary to map choice to settings
    settings = {
        "1": (10, 30, 3),
        "2": (12, 20, 2),
        "3": (15, 12, 1),
    }

    while True:
        choice = input("\n  Your choice (1/2/3): ").strip()
        if choice in settings:
            return settings[choice]
        print("  ⚠  Please enter 1, 2, or 3.")


def display_question(q_num, total, question_data, timer, hints_left):
    """Print the current question, options, and timer."""
    clear_screen()
    print_banner()

    # Progress info
    print(f"\n  Question {q_num} of {total}   |   Topic: {question_data['topic']}")
    print(f"  ⏱  Time left: {timer.seconds_left():>2} sec   |   💡 Hints left: {hints_left}")
    print_divider()

    # The question text
    print(f"\n  {question_data['question']}\n")

    # Print all options using a for loop + enumerate
    letters = ["A", "B", "C", "D"]
    for i, option in enumerate(question_data["options"]):
        print(f"    [{letters[i]}]  {option}")

    print()
    print("  Type A/B/C/D to answer   |   H for hint   |   Q to quit")
    print_divider()


def get_user_answer(valid_choices):
    """
    Get a valid answer from the user.
    Returns the user's input as uppercase.
    """
    while True:
        answer = input("  Your answer: ").strip().upper()
        if answer in valid_choices:
            return answer
        print(f"  ⚠  Invalid input. Choose from: {', '.join(valid_choices)}")


def calculate_bonus(seconds_left, max_seconds):
    """
    Calculate time bonus points.
    More time left = more bonus.
    """
    if seconds_left <= 0:
        return 0
    # Bonus: up to 5 extra points based on speed
    bonus = round((seconds_left / max_seconds) * 5)
    return bonus


# MAIN GAME FUNCTION

def play_quiz(player_name, num_questions, time_limit, hints_allowed):
    """
    Core game loop.
    Uses: lists, dicts, tuples, sets, loops, conditionals, timer.
    """

    # Pick a random subset of questions using a set trick
    import random
    selected = random.sample(QUESTIONS, min(num_questions, len(QUESTIONS)))

    score = 0
    correct_count = 0
    wrong_count = 0
    hints_used = 0
    hints_left = hints_allowed
    topics_wrong = set()  # Track which topics the player struggled with (SET!)

    letters_to_index = {"A": 0, "B": 1, "C": 2, "D": 3}
    valid_input = {"A", "B", "C", "D", "H", "Q"}

    # ── Loop through each question ──
    for q_num, question in enumerate(selected, start=1):

        timer = CountdownTimer(time_limit)
        timer.start()

        # Show the question
        display_question(q_num, len(selected), question, timer, hints_left)

        # Get input
        user_input = get_user_answer(valid_input)

        # ── Handle HINT request ──
        if user_input == "H":
            if hints_left > 0:
                print(f"\n  💡 HINT: {question['hint']}")
                hints_left -= 1
                hints_used += 1
                time.sleep(2)
                # Re-display question and get answer
                display_question(q_num, len(selected), question, timer, hints_left)
                user_input = get_user_answer({"A", "B", "C", "D", "Q"})
            else:
                print("\n  ❌ No hints left!")
                time.sleep(1)
                display_question(q_num, len(selected), question, timer, hints_left)
                user_input = get_user_answer({"A", "B", "C", "D", "Q"})

        # ── Handle QUIT ──
        if user_input == "Q":
            timer.stop()
            print("\n  👋 You quit the game. Your progress has been saved.")
            break

        timer.stop()

        # ── Check if timer expired ──
        if timer.expired:
            print("\n  ⏰ Time's up! Moving to next question...")
            wrong_count += 1
            topics_wrong.add(question["topic"])  # add to set of weak topics
            time.sleep(2)
            continue

        # ── Check answer ──
        chosen_index = letters_to_index[user_input]
        correct_index = question["answer"]
        correct_letter = ["A", "B", "C", "D"][correct_index]

        if chosen_index == correct_index:
            bonus = calculate_bonus(timer.seconds_left(), time_limit)
            earned = question["points"] + bonus
            score += earned
            correct_count += 1
            print(f"\n  ✅ CORRECT!  +{question['points']} pts", end="")
            if bonus > 0:
                print(f"  +{bonus} speed bonus!", end="")
            print()
        else:
            wrong_count += 1
            topics_wrong.add(question["topic"])  # track weak topic in set
            print(f"\n  ❌ WRONG!  Correct answer was [{correct_letter}]: {question['options'][correct_index]}")

        time.sleep(2)

    # ── End of game summary ──
    clear_screen()
    print_banner()
    print(f"\n  🎉 Game over, {player_name}!\n")
    print_divider()
    print(f"  Final Score    : {score}")
    print(f"  Correct        : {correct_count} / {len(selected)}")
    print(f"  Wrong          : {wrong_count}")
    print(f"  Hints used     : {hints_used}")

    percentage = (correct_count / len(selected)) * 100
    print(f"  Accuracy       : {percentage:.1f}%")

    # Grade using conditionals
    if percentage >= 90:
        grade = "S  🏆 Python Master!"
    elif percentage >= 70:
        grade = "A  🎯 Great job!"
    elif percentage >= 50:
        grade = "B  📚 Keep practicing!"
    else:
        grade = "C  💪 Don't give up!"

    print(f"  Grade          : {grade}")

    # Show weak topics from the set
    if topics_wrong:
        print(f"\n  📌 Topics to review: {', '.join(topics_wrong)}")

    print_divider()

    # Save to leaderboard
    leaderboard.append((player_name, score, len(selected)))
    print("\n  ✅ Score saved to leaderboard!")



# MAIN MENU  (entry point)

def main():
    while True:
        clear_screen()
        print_banner()
        print("\n  MAIN MENU")
        print_divider()
        print("  [1]  Start New Game")
        print("  [2]  View Leaderboard")
        print("  [3]  Quit")
        print_divider()

        choice = input("\n  Your choice: ").strip()

        if choice == "1":
            name = get_player_name()
            num_q, time_lim, hints = choose_difficulty()
            play_quiz(name, num_q, time_lim, hints)
            input("\n  Press Enter to return to menu...")

        elif choice == "2":
            clear_screen()
            print_banner()
            show_leaderboard()
            input("\n  Press Enter to return to menu...")

        elif choice == "3":
            clear_screen()
            print("\n  👋 Thanks for playing! Keep coding! 🐍\n")
            break

        else:
            print("  ⚠  Invalid choice. Enter 1, 2, or 3.")
            time.sleep(1)



# Run the program


if __name__ == "__main__":
    main()
