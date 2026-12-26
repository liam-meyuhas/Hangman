"""
tests.py - בדיקות assert לכל פונקציות הלוגיקה.
אפשר להריץ לבד: python tests.py
"""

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
    find_player,
    update_leaderboard,
    sort_leaderboard,
)


def run_tests():
    """
    מריצה בדיקות assert לכל פונקציות הלוגיקה.
    מדפיסה הודעה אם כולן עברו; נעצרת עם AssertionError אם אחת נכשלה.
    """
    small_bank = [["cat", "animals", 1], ["dog", "animals", 1], ["apple", "food", 1]]

    # get_categories
    assert get_categories(small_bank) == ["animals", "food"]
    assert get_categories([["cat", "animals", 1]]) == ["animals"]
    assert get_categories([]) == []                                  # קצה: מאגר ריק

    # filter_words
    assert filter_words(small_bank, "animals", 1) == ["cat", "dog"]
    assert filter_words(small_bank, "food", 1) == ["apple"]
    assert filter_words(small_bank, "food", 3) == []                 # קצה: אין התאמה
    assert filter_words([], "food", 1) == []                         # קצה: מאגר ריק

    # build_display
    assert build_display("cat", []) == "_ _ _"
    assert build_display("cat", ["a"]) == "_ a _"
    assert build_display("banana", ["a", "n"]) == "_ a n a n a"      # אותיות חוזרות
    assert build_display("", []) == ""                               # קצה: מילה ריקה

    # check_guess
    assert check_guess("cat", [], "c") == "hit"
    assert check_guess("cat", [], "z") == "miss"
    assert check_guess("cat", ["c"], "c") == "repeat"
    assert check_guess("cat", [], "ab") == "invalid"                 # קצה: שתי אותיות
    assert check_guess("cat", [], "") == "invalid"                   # קצה: קלט ריק
    assert check_guess("cat", [], "5") == "invalid"                  # קצה: ספרה
    assert check_guess("cat", [], "א") == "invalid"                  # קצה: אות בעברית

    # count_wrong
    assert count_wrong("cat", ["c", "x", "y"]) == 2
    assert count_wrong("cat", ["c", "a", "t"]) == 0
    assert count_wrong("cat", []) == 0                               # קצה: אין ניחושים

    # is_won
    assert is_won("cat", ["c", "a", "t"]) == True
    assert is_won("cat", ["c", "a"]) == False
    assert is_won("aaa", ["a"]) == True                              # קצה: אותה אות

    # pick_hint
    assert pick_hint("cat", []) == "c"
    assert pick_hint("cat", ["c"]) == "a"
    assert pick_hint("cat", ["c", "a", "t"]) == ""                   # קצה: לא נשאר כלום

    # calc_score
    assert calc_score(1, 0, 0, True) == 40
    assert calc_score(2, 5, 1, True) == 15
    assert calc_score(3, 0, 0, False) == 0                           # הפסד
    assert calc_score(1, 5, 2, True) == 0                            # קצה: אף פעם לא שלילי

    # next_difficulty
    assert next_difficulty(1, True) == 2
    assert next_difficulty(2, False) == 1
    assert next_difficulty(3, True) == 3                             # קצה: רמה מקסימלית
    assert next_difficulty(1, False) == 1                            # קצה: רמה מינימלית

    # find_player
    board = [["Dana", 40, 2], ["Avi", 25, 1]]
    assert find_player(board, "Dana") == 0
    assert find_player(board, "Avi") == 1
    assert find_player(board, "Noa") == -1                           # לא נמצא
    assert find_player([], "Dana") == -1                             # קצה: טבלה ריקה

    # update_leaderboard
    board = [["Dana", 40, 2]]
    update_leaderboard(board, "Dana", 10)
    assert board == [["Dana", 50, 3]]
    update_leaderboard(board, "Avi", 20)
    assert board == [["Dana", 50, 3], ["Avi", 20, 1]]
    empty_board = []
    update_leaderboard(empty_board, "Noa", 0)                        # קצה: טבלה ריקה, 0 נקודות
    assert empty_board == [["Noa", 0, 1]]

    # sort_leaderboard
    board = [["A", 10, 1], ["B", 30, 1], ["C", 20, 1]]
    assert sort_leaderboard(board) == [["B", 30, 1], ["C", 20, 1], ["A", 10, 1]]
    assert board == [["A", 10, 1], ["B", 30, 1], ["C", 20, 1]]       # המקורית לא השתנתה
    assert sort_leaderboard([["A", 10, 1], ["B", 10, 1]]) == [["A", 10, 1], ["B", 10, 1]]  # ניקוד שווה
    assert sort_leaderboard([]) == []                                # קצה: טבלה ריקה

    print("All tests passed!")


if __name__ == "__main__":
    run_tests()
