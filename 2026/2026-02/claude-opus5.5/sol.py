import sys

COLORS = "roygbv"


def dist(cur, nxt):
    return (nxt - cur - 1) % 6 + 1


def part1(prog):
    cur = total = 0
    for nxt in prog:
        total += dist(cur, nxt)
        cur = nxt
    return total


def part2(prog):
    counts = [prog.count(c) for c in range(6)]
    cur = total = 0
    for _ in prog:
        nxt = max((c for c in range(6) if counts[c]), key=lambda c: dist(cur, c))
        counts[nxt] -= 1
        total += dist(cur, nxt)
        cur = nxt
    return total


path = sys.argv[1] if len(sys.argv) > 1 else "../input.txt"
for line in open(path).read().split():
    prog = [COLORS.index(c) for c in line]
    print(line[:20], part1(prog), part2(prog))
