"""איקס עיגול — משחק בטרמינל, נגד חבר או נגד המחשב."""

import random

EMPTY = " "
PLAYER_X = "X"
PLAYER_O = "O"
WIN_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def new_board():
    return [EMPTY] * 9


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_full(board):
    return EMPTY not in board


def empty_cells(board):
    return [i for i, cell in enumerate(board) if cell == EMPTY]


def print_board(board):
    def cell(i):
        return board[i] if board[i] != EMPTY else str(i + 1)

    print()
    print(f"  {cell(0)} | {cell(1)} | {cell(2)}")
    print(" ---+---+---")
    print(f"  {cell(3)} | {cell(4)} | {cell(5)}")
    print(" ---+---+---")
    print(f"  {cell(6)} | {cell(7)} | {cell(8)}")
    print()


def ask_mode():
    print("איקס עיגול")
    print("1 — שני שחקנים")
    print("2 — נגד המחשב")
    while True:
        choice = input("בחרו מצב (1 או 2): ").strip()
        if choice in ("1", "2"):
            return choice
        print("הקלידו 1 או 2.")


def ask_human_symbol():
    while True:
        choice = input("באיזה סימן לשחק? (X או O): ").strip().upper()
        if choice in (PLAYER_X, PLAYER_O):
            return choice
        print("הקלידו X או O.")


def human_move(board, symbol):
    options = empty_cells(board)
    while True:
        raw = input(f"תור {symbol}. בחרו משבצת (1-9): ").strip()
        if not raw.isdigit():
            print("הקלידו מספר בין 1 ל-9.")
            continue
        index = int(raw) - 1
        if index not in options:
            print("המשבצת תפוסה או לא קיימת. נסו שוב.")
            continue
        board[index] = symbol
        return


def computer_move(board, computer, human):
    # נצחון מיידי, אחר כך חסימת היריב, אחר כך מרכז, פינות, ואז אקראי.
    for index in empty_cells(board):
        trial = board[:]
        trial[index] = computer
        if winner(trial) == computer:
            board[index] = computer
            print(f"המחשב בחר משבצת {index + 1}.")
            return

    for index in empty_cells(board):
        trial = board[:]
        trial[index] = human
        if winner(trial) == human:
            board[index] = computer
            print(f"המחשב בחר משבצת {index + 1}.")
            return

    for preferred in (4, 0, 2, 6, 8, 1, 3, 5, 7):
        if preferred in empty_cells(board):
            board[preferred] = computer
            print(f"המחשב בחר משבצת {preferred + 1}.")
            return

    index = random.choice(empty_cells(board))
    board[index] = computer
    print(f"המחשב בחר משבצת {index + 1}.")


def play():
    mode = ask_mode()
    board = new_board()

    if mode == "2":
        human = ask_human_symbol()
        computer = PLAYER_O if human == PLAYER_X else PLAYER_X
        current = PLAYER_X
    else:
        human = None
        computer = None
        current = PLAYER_X

    while True:
        print_board(board)

        if mode == "2" and current == computer:
            computer_move(board, computer, human)
        else:
            human_move(board, current)

        found = winner(board)
        if found:
            print_board(board)
            if mode == "2" and found == computer:
                print("המחשב ניצח.")
            elif mode == "2" and found == human:
                print("ניצחת!")
            else:
                print(f"שחקן {found} ניצח!")
            return

        if is_full(board):
            print_board(board)
            print("תיקו.")
            return

        current = PLAYER_O if current == PLAYER_X else PLAYER_X


def main():
    while True:
        play()
        again = input("לשחק שוב? (כ/ל): ").strip()
        if again not in ("כ", "כן", "y", "Y", "yes"):
            print("להתראות.")
            break
        print()


if __name__ == "__main__":
    main()
