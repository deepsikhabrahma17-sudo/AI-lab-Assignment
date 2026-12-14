import argparse
from time import perf_counter

from search import explore


def display(size, placement):
    width = len(str(size))
    print(" " * (width + 3) + " ".join(f"{col:>{width}}" for col in range(1, size + 1)))
    for row in range(size):
        queen = placement[row] if row < len(placement) else -1
        cells = ["Q" if col == queen else "·" for col in range(size)]
        print(f"{row + 1:>{width}} │ " + " ".join(f"{cell:>{width}}" for cell in cells))


def run(size, mode, show_all):
    placement = ()
    counts = {"place": 0, "remove": 0, "solution": 0}
    result = None
    start = perf_counter()
    for event in explore(size):
        counts[event.kind] += 1
        if mode == "trace":
            if event.kind == "place":
                print(f"Place at row {len(event.placement)}, column {event.placement[-1] + 1}.")
            elif event.kind == "remove":
                print(f"Remove from row {len(placement)}, column {placement[-1] + 1}.")
            else:
                print("Solution found.")
            display(size, event.placement)
            print()
        if event.kind == "solution":
            if show_all:
                print(f"Solution {counts['solution']}")
                display(size, event.placement)
                print()
            if result is None:
                result = event.placement
            if mode != "all":
                break
        placement = event.placement
    elapsed = (perf_counter() - start) * 1000

    if result is None:
        print(f"No solution exists for N = {size}.")
    elif mode != "trace" and not show_all:
        print("First solution" if mode == "all" else "Solution")
        display(size, result)

    print(f"Solutions: {counts['solution']:,}")
    print(f"Queens placed: {counts['place']:,}")
    print(f"Queens removed: {counts['remove']:,}")
    print(f"Elapsed: {elapsed:.2f} ms")


def main():
    parser = argparse.ArgumentParser(description="Solve N-Queens using iterative backtracking.")
    parser.add_argument("size", nargs="?", type=int, help="board size from 1 to 14")
    parser.add_argument("--mode", choices=("first", "all", "trace"))
    parser.add_argument("--show-all", action="store_true", help="print every solution in all mode")
    args = parser.parse_args()

    size = args.size
    if size is None:
        print("N-Queens")
        while size is None:
            value = input("Board size [8]: ").strip() or "8"
            if value.isdecimal() and 1 <= int(value) <= 14:
                size = int(value)
            else:
                print("Enter a whole number from 1 to 14.")
    elif not 1 <= size <= 14:
        parser.error("board size must be between 1 and 14")

    mode = args.mode
    if mode is None and args.size is None:
        modes = {"1": "first", "2": "all", "3": "trace"}
        print("1. First solution\n2. Count all solutions\n3. Step-by-step trace")
        while mode is None:
            mode = modes.get(input("Choose a mode [1]: ").strip() or "1")
            if mode is None:
                print("Choose 1, 2, or 3.")
    mode = mode or "first"
    if args.show_all and mode != "all":
        parser.error("--show-all requires all mode")
    run(size, mode, args.show_all)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
