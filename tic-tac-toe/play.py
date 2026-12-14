import argparse

from game import Position, best_move, choices


def show(position):
    for row in range(3):
        cells = range(3 * row, 3 * row + 3)
        print(" │ ".join(position.mark(cell) or str(cell + 1) for cell in cells))
        if row < 2:
            print("──┼───┼──")


def select_mode():
    print("1. Two players\n2. Play the computer as X\n3. Play the computer as O")
    while True:
        answer = input("Choose a mode [1]: ").strip() or "1"
        if answer in {"1", "2", "3"}:
            return {"1": "two", "2": "x", "3": "o"}[answer]
        print("Choose 1, 2, or 3.")


def select_move(position, values):
    while True:
        answer = input(f"{position.turn} to move (1–9, ? for analysis, q to quit): ").strip().lower()
        if answer == "q":
            return None
        if answer == "?":
            preferred = best_move(position, values)
            for cell, score in values.items():
                relative = score if position.turn == "X" else -score
                result = "Win" if relative > 0 else "Loss" if relative < 0 else "Draw"
                label = " · best score" if score == values[preferred] else ""
                print(f"{cell + 1}: {result}{label}")
        elif len(answer) == 1 and answer in "123456789" and int(answer) - 1 in values:
            return int(answer) - 1
        else:
            print("Choose an empty square.")


def main():
    parser = argparse.ArgumentParser(description="Play Tic-Tac-Toe with minimax.")
    parser.add_argument("--mode", choices=("two", "x", "o"))
    args = parser.parse_args()
    mode = args.mode or select_mode()
    position = Position()

    while True:
        print()
        show(position)
        for player in ("X", "O"):
            if position.wins(player):
                print(f"{player} wins.")
                return
        if not position.vacant():
            print("Draw.")
            return

        values = choices(position)
        if mode != "two" and position.turn != mode.upper():
            cell = best_move(position, values)
            print(f"Computer places {position.turn} in square {cell + 1}.")
        else:
            cell = select_move(position, values)
            if cell is None:
                return
        position = position.place(cell)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
