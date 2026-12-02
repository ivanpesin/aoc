from pathlib import Path
from sys import argv


COLORS = "roygbv"


def distance(start, end):
    return (end - start) % len(COLORS) or len(COLORS)


def solve(program):
    counts = [0] * len(COLORS)
    part_one = current = 0
    for color in program:
        target = COLORS.index(color)
        part_one += distance(current, target)
        counts[target] += 1
        current = target

    part_two = current = 0
    # Each color is exhausted before moving backward around the cycle.
    for color in "rvbgyo":
        target = COLORS.index(color)
        if counts[target]:
            part_two += distance(current, target) + len(COLORS) * (counts[target] - 1)
            current = target

    return part_one, part_two


if __name__ == "__main__":
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "input.txt"
    for line in path.read_text().splitlines():
        if program := line.strip():
            print(*solve(program))
