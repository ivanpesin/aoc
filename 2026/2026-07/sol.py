import sys, re
from sympy import Symbol, linsolve

data = open(sys.argv[1]).readlines()
points, xeqs, yeqs = {}, [], []

point = lambda name: points.setdefault(name, Symbol(name))

for s in data:
    if 'is at' in s:
        loc, coord = re.findall(r'(\S+) is at (\S+)', s)[0]
        dx, dy = map(int, coord.split(','))
        expr = point(loc)
    elif 'from' in s:
        loc, delta, src = re.findall(r'(\S+) is (\S+) from (\S+)', s)[0]
        dx, dy = map(int, delta.split(','))
        expr = point(loc) - point(src)
    elif 'between' in s:
        loc, a, b = re.findall(r'(\S+) is between (\S+) and (\S+)', s)[0]
        dx, dy = 0, 0
        expr = 2 * point(loc) - point(a) - point(b)
    else: continue

    xeqs.append(expr - dx)
    yeqs.append(expr - dy)

loc = list(points.values())
xs, = linsolve(xeqs, loc)
ys, = linsolve(yeqs, loc)
grid = dict(zip(points, zip(xs, ys)))

print(f"p1: {grid['SHOVEL']}")
if 'X' in grid: print(f"p2: {grid['X']}")