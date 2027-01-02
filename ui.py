"""
ui.py - פונקציות הקלט והפלט (input / print) של המשחק.
החישובים עצמם נעשים בפונקציות של logic.py.
"""

import random

from data import WORD_BANK, MAX_WRONG, MAX_HINTS, HINT_PENALTY, MIN_LEVEL, HANGMAN_PICS
from logic import (
    get_categories,
    filter_words,
    build_display,
    check_guess,
    count_wrong,
    is_won,
    pick_hint,
    calc_score,
    next_difficulty,
    update_leaderboard,
    sort_leaderboard,
)


# ==========================================================
# קלט מהשחקן
# ==========================================================

def ask_choice(prompt, options):
    """
    מקבלת: prompt - הטקסט שמוצג, options - רשימת המחרוזות המותרות.
    מחזירה: האפשרות שהשחקן הקליד. שואלת שוב עד שהתשובה תקינה.
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print("Invalid choice. Please type one of:", ", ".join(options))


def ask_name():
    """
    מחזירה: שם שחקן לא ריק (האות הראשונה גדולה).
    שואלת שוב עד שהשם לא ריק.
    """
    while True:
        name = input("Your name: ").strip()
        if name != "":
            return name.title()
        print("The name cannot be empty.")


def ask_category(categories):
    """
    מקבלת: categories - רשימת הקטגוריות.
    מציגה את הקטגוריות עם מספרים ומבקשת מהשחקן לבחור אחת.
    מחזירה: שם הקטגוריה שנבחרה.
    """
    print("\nCategories:")
    category_numbers = []
    for i in range(len(categories)):
        number = str(i + 1)
        print(number + ". " + categories[i])
        category_numbers.append(number)

    choice = ask_choice("Choose a category number: ", category_numbers)
    return categories[int(choice) - 1]


# ==========================================================
# הצגת מידע
# ==========================================================

def show_leaderboard(leaderboard):
    """מדפיסה את 5 השחקנים המובילים, ממוינים לפי סך הנקודות."""
    print("\n===== LEADERBOARD =====")
    if len(leaderboard) == 0:
        print("No players yet.")
        return

    ranked = sort_leaderboard(leaderboard)
    place = 1
    for row in ranked[:5]:
        name = row[0]
        total = row[1]
        games = row[2]
        print(str(place) + ". " + name + " - " + str(total) + " points (" + str(games) + " games)")
        place += 1


def show_rules():
    """מדפיסה את חוקי המשחק."""
    print("\n===== RULES =====")
    print("- Guess the secret word one letter at a time.")
    print("- You can make", MAX_WRONG, "wrong guesses before you lose.")
    print("- Type ? to get a hint (up to", MAX_HINTS, "per word, -" + str(HINT_PENALTY), "points each).")
    print("- Win a round and the next word gets harder. Lose and it gets easier.")
    print("- Harder words and fewer mistakes give more points.")


def show_round_state(secret, guessed, wrong, hints_used):
    """מדפיסה את הציור, את המילה ואת מה שנשאר לשחקן בסיבוב."""
    print(HANGMAN_PICS[wrong])
    print("Word:", build_display(secret, guessed))
    print("Wrong guesses left:", MAX_WRONG - wrong, "| Hints left:", MAX_HINTS - hints_used)
    print("Guessed:", " ".join(guessed))


# ==========================================================
# המשחק עצמו
# ==========================================================

def play_round(secret):
    """
    משחקת סיבוב אחד עם השחקן (קלט ופלט).
    מקבלת: secret - המילה הסודית.
    מחזירה: רשימה [won, wrong, hints_used] -
            האם ניצח, כמה טעויות היו, וכמה רמזים נלקחו.
    """
    guessed = []
    hints_used = 0

    while True:
        wrong = count_wrong(secret, guessed)
        show_round_state(secret, guessed, wrong, hints_used)

        # בדיקה אם הסיבוב נגמר
        if is_won(secret, guessed):
            print("You got it! The word was:", secret)
            return [True, wrong, hints_used]
        if wrong >= MAX_WRONG:
            print("Game over! The word was:", secret)
            return [False, wrong, hints_used]

        guess = input("Guess a letter (or ? for a hint): ").strip().lower()

        # בקשת רמז
        if guess == "?":
            if hints_used >= MAX_HINTS:
                print("No hints left.")
            else:
                letter = pick_hint(secret, guessed)
                guessed.append(letter)
                hints_used += 1
                print("Hint: the word has the letter", letter)
            continue

        # ניחוש של אות
        result = check_guess(secret, guessed, guess)
        if result == "invalid":
            print("Please type exactly one English letter (a-z).")
        elif result == "repeat":
            print("You already tried that letter.")
        elif result == "hit":
            guessed.append(guess)
            print("Good guess!")
        else:
            guessed.append(guess)
            print("Wrong!")


def choose_word(category, difficulty, used_words):
    """
    מקבלת: category - הקטגוריה, difficulty - רמת הקושי,
           used_words - המילים שכבר הופיעו אצל השחקן.
    מחזירה: מילה אקראית מהקטגוריה ומהרמה, עדיף כזאת שעוד לא הופיעה.
            אם כל המילים ברמה הזאת כבר הופיעו - בוחרת מכולן מחדש,
            חוץ מהמילה האחרונה, כדי שאותה מילה לא תופיע פעמיים ברצף.
    """
    candidates = filter_words(WORD_BANK, category, difficulty)
    available = []
    for word in candidates:
        if word not in used_words:
            available.append(word)

    # כל המילים ברמה כבר הופיעו - בוחרים מכולן מחדש, חוץ מהמילה האחרונה
    if len(available) == 0:
        for word in candidates:
            if word != used_words[-1]:
                available.append(word)
    return random.choice(available)


def play_session(leaderboard):
    """
    שחקן אחד משחק כמה סיבובים. רמת הקושי משתנה אחרי כל סיבוב.
    משנה: leaderboard - מוסיפה את הנקודות של השחקן אחרי כל סיבוב.
    """
    name = ask_name()
    category = ask_category(get_categories(WORD_BANK))

    difficulty = MIN_LEVEL
    used_words = []

    while True:
        secret = choose_word(category, difficulty, used_words)
        used_words.append(secret)

        print("\n--- Category:", category, "| Level:", difficulty, "---")
        result = play_round(secret)
        won = result[0]
        wrong = result[1]
        hints_used = result[2]

        points = calc_score(difficulty, wrong, hints_used, won)
        update_leaderboard(leaderboard, name, points)
        print("Points this round:", points)
        show_leaderboard(leaderboard)    # הצגת הלוח אוטומטית אחרי כל סיבוב

        difficulty = next_difficulty(difficulty, won)

        again = ask_choice("Play another word? (y/n): ", ["y", "n"])
        if again == "n":
            return
