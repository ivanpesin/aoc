import sys
from collections import Counter
from math import prod
from pathlib import Path

name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
ids = map(int, (Path(__file__).parent.parent / name).read_text().split())
ranked = [id for id, _ in Counter(ids).most_common()]

print(prod(ranked[:3]))
print(prod(ranked[-3:]))
