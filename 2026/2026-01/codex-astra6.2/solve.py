import sys
from collections import Counter
from math import prod
from pathlib import Path


def solve(data):
    counts = Counter(map(int, data.split()))
    ids = sorted(counts, key=counts.get)
    return prod(ids[-3:]), prod(ids[:3])


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "input.txt"
    print(*solve(path.read_text()), sep="\n")
