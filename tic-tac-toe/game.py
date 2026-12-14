from dataclasses import dataclass
from functools import cache

LINES = (7, 56, 448, 73, 146, 292, 273, 84)


@dataclass(frozen=True)
class Position:
    x: int = 0
    o: int = 0
    turn: str = "X"

    def wins(self, player):
        marks = self.x if player == "X" else self.o
        return tuple(line for line in LINES if marks & line == line)

    def vacant(self):
        return tuple(cell for cell in range(9) if not (self.x | self.o) & (1 << cell))

    def mark(self, cell):
        flag = 1 << cell
        if self.x & flag:
            return "X"
        if self.o & flag:
            return "O"
        return None

    def place(self, cell):
        flag = 1 << cell
        if self.turn == "X":
            return Position(self.x | flag, self.o, "O")
        return Position(self.x, self.o | flag, "X")


@cache
def minimax(position):
    free = position.vacant()
    if position.wins("X"):
        return 1 + len(free)
    if position.wins("O"):
        return -1 - len(free)
    if not free:
        return 0

    values = (minimax(position.place(cell)) for cell in free)
    return max(values) if position.turn == "X" else min(values)


def choices(position):
    return {cell: minimax(position.place(cell)) for cell in position.vacant()}


def best_move(position, values):
    choose = max if position.turn == "X" else min
    return choose(values, key=values.__getitem__)
