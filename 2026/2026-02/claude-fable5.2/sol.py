import sys
from collections import Counter

COLORS = "roygbv"


def part1(program):
    pos = total = 0
    for target in program:
        total += (target - pos - 1) % 6 + 1
        pos = target
    return total


def part2(program):
    left = Counter(program)
    pos = total = 0
    for _ in program:
        dist = next(d for d in range(6, 0, -1) if left[(pos + d) % 6])
        pos = (pos + dist) % 6
        left[pos] -= 1
        total += dist
    return total


for line in open(sys.argv[1]).read().split():
    program = [COLORS.index(color) for color in line]
    print(part1(program), part2(program))
