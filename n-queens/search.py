from dataclasses import dataclass


@dataclass
class Frame:
    columns: int
    down: int
    up: int
    remaining: int


@dataclass(frozen=True)
class Event:
    kind: str
    placement: tuple[int, ...]


def explore(size: int):
    if size < 1:
        raise ValueError("Board size must be positive.")

    full = (1 << size) - 1
    stack = [Frame(0, 0, 0, full)]
    placement = []

    while stack:
        frame = stack[-1]
        if not frame.remaining:
            stack.pop()
            if placement:
                placement.pop()
                yield Event("remove", tuple(placement))
            continue

        bit = frame.remaining & -frame.remaining
        frame.remaining ^= bit
        placement.append(bit.bit_length() - 1)
        yield Event("place", tuple(placement))

        columns = frame.columns | bit
        if columns == full:
            yield Event("solution", tuple(placement))
            stack.append(Frame(0, 0, 0, 0))
            continue

        down = (frame.down | bit) << 1
        up = (frame.up | bit) >> 1
        remaining = full & ~(columns | down | up)
        stack.append(Frame(columns, down, up, remaining))
