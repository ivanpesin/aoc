import sys
from collections import Counter
from pathlib import Path


COLORS = "roygbv"


def step(position, color):
    return (COLORS.index(color) - position) % 6 or 6


def solve(program):
    distance = 0
    for color in program:
        distance += step(distance, color)

    counts = Counter(program)
    rearranged = 0
    # Greedy order runs backward from red, exhausting each color on arrival.
    for color in "rvbgyo":
        if counts[color]:
            rearranged += step(rearranged, color) + 6 * (counts[color] - 1)

    return distance, rearranged


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "input.txt"
    for program in path.read_text().split():
        print(*solve(program))
