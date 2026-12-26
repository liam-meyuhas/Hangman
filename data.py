"""
data.py - הנתונים וההגדרות של המשחק (נתונים מומצאים).
אין כאן פונקציות - רק קבועים שקבצים אחרים משתמשים בהם.
"""

# ==========================================================
# מאגר המילים
# ==========================================================

# רשימה של רשימות. כל שורה היא [מילה, קטגוריה, רמת קושי]
# רמת קושי: 1 = קל, 2 = בינוני, 3 = קשה
# בכל קטגוריה יש 4 מילים לכל רמה. מילים באותיות אנגליות קטנות בלבד (a-z)
WORD_BANK = [
    ["cat", "animals", 1],
    ["dog", "animals", 1],
    ["cow", "animals", 1],
    ["fish", "animals", 1],
    ["horse", "animals", 2],
    ["rabbit", "animals", 2],
    ["monkey", "animals", 2],
    ["turtle", "animals", 2],
    ["elephant", "animals", 3],
    ["chameleon", "animals", 3],
    ["crocodile", "animals", 3],
    ["kangaroo", "animals", 3],
    ["apple", "food", 1],
    ["pizza", "food", 1],
    ["bread", "food", 1],
    ["rice", "food", 1],
    ["banana", "food", 2],
    ["cookie", "food", 2],
    ["cheese", "food", 2],
    ["orange", "food", 2],
    ["spaghetti", "food", 3],
    ["broccoli", "food", 3],
    ["pineapple", "food", 3],
    ["avocado", "food", 3],
    ["peru", "countries", 1],
    ["italy", "countries", 1],
    ["chile", "countries", 1],
    ["spain", "countries", 1],
    ["brazil", "countries", 2],
    ["canada", "countries", 2],
    ["mexico", "countries", 2],
    ["greece", "countries", 2],
    ["portugal", "countries", 3],
    ["switzerland", "countries", 3],
    ["argentina", "countries", 3],
    ["australia", "countries", 3],
    ["mouse", "computers", 1],
    ["python", "computers", 1],
    ["code", "computers", 1],
    ["file", "computers", 1],
    ["keyboard", "computers", 2],
    ["variable", "computers", 2],
    ["monitor", "computers", 2],
    ["printer", "computers", 2],
    ["algorithm", "computers", 3],
    ["recursion", "computers", 3],
    ["processor", "computers", 3],
    ["database", "computers", 3],
]

# ==========================================================
# חוקי המשחק
# ==========================================================

MAX_WRONG = 6        # מספר הטעויות המותר לפני הפסד
MAX_HINTS = 2        # מספר הרמזים המותר בכל סיבוב
HINT_PENALTY = 10    # כמה נקודות יורדות על כל רמז
MIN_LEVEL = 1        # רמת הקושי הנמוכה ביותר
MAX_LEVEL = 3        # רמת הקושי הגבוהה ביותר

# שחקנים מומצאים כדי שטבלת השיאים לא תהיה ריקה בהתחלה
# כל שורה היא [שם, סך נקודות, מספר משחקים]
START_LEADERBOARD = [["Dana", 85, 3], ["Yossi", 40, 2]]

# ==========================================================
# ציורי האיש התלוי
# ==========================================================
# ציור לכל מספר טעויות: אינדקס 0 = אין טעויות, אינדקס 6 = הפסד
HANGMAN_PICS = [
    """
     +---+
     |   |
         |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
         |
         |
    =======""",
    """
     +---+
     |   |
     O   |
     |   |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =======""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =======""",
]
