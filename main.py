"""
Project: Hangman Plus (איש תלוי)
Submitted by: ליאם מיוחס, ספיר מועלם
How to run: Python 3 only, no extra libraries.
  VS Code: open the folder and run `python main.py` in the terminal.
Environment we worked in: VS Code

main.py - נקודת הכניסה של המשחק: מריץ את הבדיקות ואז את התפריט הראשי.

מבנה הקבצים:
  data.py  - מאגר המילים, חוקי המשחק וציורי האיש התלוי
  logic.py - פונקציות לוגיקה (מחשבות ומחזירות ערך, בלי print / input)
  tests.py - בדיקות assert לפונקציות הלוגיקה
  ui.py    - פונקציות קלט ופלט והמשחק עצמו
  main.py  - התפריט הראשי
"""

from data import START_LEADERBOARD
from tests import run_tests
from ui import ask_choice, show_leaderboard, show_rules, play_session


def main():
    """התפריט הראשי של המשחק. רץ עד שהשחקן בוחר לצאת."""
    # העתקה של טבלת ההתחלה, כדי שהמשחק לא ישנה את הנתונים ב-data.py
    leaderboard = []
    for row in START_LEADERBOARD:
        leaderboard.append([row[0], row[1], row[2]])

    print("Welcome to Hangman Plus!")
    while True:
        print("\n===== MENU =====")
        print("1. Play")
        print("2. Leaderboard")
        print("3. Rules")
        print("4. Exit")
        choice = ask_choice("Choose 1-4: ", ["1", "2", "3", "4"])

        if choice == "1":
            play_session(leaderboard)
            show_leaderboard(leaderboard)    # הצגת הלוח אוטומטית בסיום המשחק
        elif choice == "2":
            show_leaderboard(leaderboard)
        elif choice == "3":
            show_rules()
        else:
            print("Bye!")
            return


if __name__ == "__main__":
    run_tests()
    main()
