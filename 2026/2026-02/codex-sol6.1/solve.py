from pathlib import Path
import sys


COLORS = "roygbv"


def solve(program):
    instructions = [COLORS.index(color) for color in program.strip()]
    position = 0
    part1 = 0
    for target in instructions:
        part1 += (target - position) % 6 or 6
        position = target

    counts = [instructions.count(color) for color in range(6)]
    position = 0
    part2 = 0
    while any(counts):
        for distance in range(6, 0, -1):
            target = (position + distance) % 6
            if counts[target]:
                part2 += distance + 6 * (counts[target] - 1)
                counts[target] = 0
                position = target
                break

    return part1, part2


if __name__ == "__main__":
    default = Path(__file__).resolve().parent.parent / "input.txt"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    for program in path.read_text().split():
        print(*solve(program))
