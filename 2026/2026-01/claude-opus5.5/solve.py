import sys
from collections import Counter
from math import prod
from pathlib import Path

path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent / "input.txt"
ranked = [id for id, _ in Counter(Path(path).read_text().split()).most_common()]

print(prod(map(int, ranked[:3])))
print(prod(map(int, ranked[-3:])))
