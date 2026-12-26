"""
logic.py - פונקציות הלוגיקה של המשחק.
כל הפונקציות כאן רק מחשבות ומחזירות ערך - אין בהן print או input,
ולכן קל לבדוק אותן (ראו tests.py).
"""

from data import MAX_WRONG, HINT_PENALTY, MIN_LEVEL, MAX_LEVEL


# ==========================================================
# מאגר המילים
# ==========================================================

def get_categories(word_bank):
    """
    מקבלת: word_bank - רשימה של שורות [מילה, קטגוריה, רמת קושי].
    מחזירה: רשימה של הקטגוריות, כל אחת פעם אחת, לפי סדר הופעתן.
    משנה: כלום.
    """
    categories = []
    for row in word_bank:
        category = row[1]
        if category not in categories:
            categories.append(category)
    return categories


def filter_words(word_bank, category, difficulty):
    """
    מקבלת: word_bank - רשימה של שורות [מילה, קטגוריה, רמת קושי],
           category - מחרוזת, difficulty - מספר שלם (1-3).
    מחזירה: רשימה של המילים שמתאימות גם לקטגוריה וגם לרמת הקושי
            (חיפוש לינארי על כל המאגר). רשימה ריקה אם אין התאמה.
    משנה: כלום.
    סיבוכיות זמן: O(n), כאשר n = מספר השורות - כל שורה נבדקת פעם אחת.
    """
    result = []
    for row in word_bank:
        if row[1] == category and row[2] == difficulty:
            result.append(row[0])
    return result


# ==========================================================
# מצב הסיבוב
# ==========================================================

def build_display(secret, guessed):
    """
    בונה את המילה כפי שהשחקן רואה אותה: אות שנוחשה מוצגת, אחרת "_".
    מקבלת: secret - המילה הסודית, guessed - רשימת האותיות שנוחשו.
    מחזירה: מחרוזת עם רווח בין התווים.
            לדוגמה: build_display("python", ["p", "t", "h"]) -> "p _ t h _ _"
    משנה: כלום.
    """
    display = ""
    for letter in secret:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()    # strip מוחקת את הרווח המיותר בסוף

def check_guess(secret, guessed, guess):
    """
    מקבלת: secret - המילה הסודית, guessed - רשימת האותיות שכבר נוסו,
           guess - המחרוזת שהשחקן הקליד.
    מחזירה: "invalid" - אם זו לא בדיוק אות אחת באנגלית (a-z),
            "repeat"  - אם האות כבר נוחשה,
            "hit"     - אם האות נמצאת במילה,
            "miss"    - אחרת.
    משנה: כלום (הפונקציה שקוראת לה מוסיפה את האות ל-guessed).
    """
    if len(guess) != 1 or not ("a" <= guess <= "z"):    # בדיקת ASCII: בין a (97) ל-z (122)
        return "invalid"
    if guess in guessed:
        return "repeat"
    if guess in secret:
        return "hit"
    return "miss"


def count_wrong(secret, guessed):
    """
    מקבלת: secret - המילה הסודית, guessed - רשימת האותיות שנוסו.
    מחזירה: כמה מהאותיות שנוחשו לא נמצאות במילה.
    משנה: כלום.
    """
    wrong = 0
    for letter in guessed:
        if letter not in secret:
            wrong += 1
    return wrong


def is_won(secret, guessed):
    """
    מקבלת: secret - המילה הסודית, guessed - רשימת האותיות שנוסו.
    מחזירה: True אם כל האותיות של המילה נוחשו, אחרת False.
    משנה: כלום.
    """
    for letter in secret:
        if letter not in guessed:
            return False
    return True


def pick_hint(secret, guessed):
    """
    מקבלת: secret - המילה הסודית, guessed - רשימת האותיות שנוסו.
    מחזירה: האות הראשונה במילה שעוד לא נוחשה,
            או "" אם כל האותיות כבר גלויות.
    משנה: כלום.
    """
    for letter in secret:
        if letter not in guessed:
            return letter
    return ""


# ==========================================================
# ניקוד ורמת קושי
# ==========================================================

def calc_score(difficulty, wrong, hints_used, won):
    """
    מקבלת: difficulty - רמת קושי (1-3), wrong - מספר הטעויות,
           hints_used - מספר הרמזים, won - True או False.
    מחזירה: הנקודות של הסיבוב. 0 אם השחקן הפסיד. אף פעם לא שלילי.
            הנוסחה: difficulty*10 + (MAX_WRONG - wrong)*5 - hints_used*HINT_PENALTY
    משנה: כלום.
    """
    if not won:
        return 0
    score = difficulty * 10 + (MAX_WRONG - wrong) * 5 - hints_used * HINT_PENALTY  # 10 לכל רמה + 5 לכל טעות שלא נוצלה - 10 לכל רמז
    if score < 0:
        score = 0
    return score


def next_difficulty(current, won):
    """
    מקבלת: current - רמת הקושי הנוכחית (1-3), won - האם השחקן ניצח.
    מחזירה: רמת הקושי הבאה - רמה אחת למעלה אחרי ניצחון,
            רמה אחת למטה אחרי הפסד, ותמיד בין 1 ל-3.
    משנה: כלום.
    """
    if won and current < MAX_LEVEL:
        return current + 1
    if not won and current > MIN_LEVEL:
        return current - 1
    return current


# ==========================================================
# טבלת השיאים
# ==========================================================

def find_player(leaderboard, name):
    """
    מקבלת: leaderboard - רשימה של שורות [שם, סך נקודות, מספר משחקים],
           name - מחרוזת.
    מחזירה: האינדקס של השורה של השחקן, או -1 אם לא נמצא (חיפוש לינארי).
    משנה: כלום.
    סיבוכיות זמן: O(n), כאשר n = מספר השחקנים - במקרה הגרוע
                  (השם לא נמצא) כל שורה נבדקת פעם אחת.
    """
    for i in range(len(leaderboard)):
        if leaderboard[i][0] == name:
            return i
    return -1


def update_leaderboard(leaderboard, name, score):
    """
    מקבלת: leaderboard - רשימה של שורות [שם, סך נקודות, מספר משחקים],
           name - מחרוזת, score - הנקודות מהסיבוב.
    מחזירה: כלום.
    משנה: leaderboard - מוסיפה את הנקודות ומשחק אחד לשורה של השחקן,
          או מוסיפה שורה חדשה [name, score, 1] אם השחקן חדש.
    """
    index = find_player(leaderboard, name)
    if index == -1:
        leaderboard.append([name, score, 1])
    else:
        leaderboard[index][1] += score
        leaderboard[index][2] += 1


def sort_leaderboard(leaderboard):
    """
    מקבלת: leaderboard - רשימה של שורות [שם, סך נקודות, מספר משחקים].
    מחזירה: רשימה חדשה ממוינת לפי סך הנקודות, מהגבוה לנמוך
            (מיון הכנסה; שחקנים עם אותו ניקוד שומרים על הסדר שלהם).
    משנה: כלום - הרשימה המקורית נשארת כמו שהייתה.
    סיבוכיות זמן: O(n^2), כאשר n = מספר השחקנים - במקרה הגרוע
                  כל שורה מושווית לכל השורות שלפניה.
    """
    # העתקה של הרשימה, כדי לא לשנות את המקורית
    result = []
    for row in leaderboard:
        result.append(row)

    # מיון הכנסה: כל שורה "זזה אחורה" עד שהיא מגיעה למקום שלה
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j][1] < current[1]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result
