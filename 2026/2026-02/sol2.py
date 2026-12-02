import sys

COLORS = "roygbv"
dist = lambda cur, nxt: (nxt - cur - 1) % len(COLORS) + 1

def part1(program):
    cur = total = 0
    for nxt in program:
        total, cur = total + dist(cur, nxt), nxt
    return total

def part2(program):
    counts = [program.count(c) for c in range(len(COLORS))]
    cur = total = 0
    for _ in program:
        nxt = max((c for c in range(len(COLORS)) if counts[c]), key=lambda c: dist(cur, c))
        counts[nxt] -= 1
        total, cur = total + dist(cur, nxt), nxt
    return total

for line in open(sys.argv[1]).read().split():
    program = [COLORS.index(color) for color in line]
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))