from collections import Counter
from math import prod
from pathlib import Path
from sys import argv

path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1] / "input.txt"
ranked = Counter(map(int, path.read_text().split())).most_common()

print(prod(container_id for container_id, _ in ranked[:3]))
print(prod(container_id for container_id, _ in ranked[-3:]))
