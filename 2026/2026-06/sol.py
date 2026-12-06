import sys, pprint, collections, functools

grid = collections.defaultdict(set)
for a,b in [s.strip().split('-') for s in open(sys.argv[1]).readlines()]:
    for d in b.split(','):
        grid[a] |= {d}; grid[d] |= {a}
corners = [ v for v in grid if len(grid[v]) == 2 ]

@functools.cache
def distance(start):
    todo, seen, dist = collections.deque([start]), {start}, {start: 0}
    while todo:
        p = todo.popleft()
        for q in [a for a in grid[p] if a not in seen]:
                seen.add(q); todo.append(q)
                dist[q] = dist[p]+1
    return dist

for p in grid:
    if len(set(distance(p)[q] for q in corners)) == 1:
        print(f"p1: {p}")
        break

# -- part 2
def gprint(g, i=0):
    for p in sorted(g, key=lambda q: tuple(reversed(g[q]))):
        if g[p][1] != i: i = g[p][1]; print("")
        print(f"{p:4} ", end="")

cA, cB, cC, cD = sorted(corners, key=lambda p: distance(corners[0])[p])
L, coord = distance(cA)[cB], {}
for p in grid:
    a, b = distance(cA)[p], distance(cB)[p]
    coord[p] = ((a - b + L) // 2, a - (a - b + L) // 2)

transforms = [
    lambda x, y: ( x,  y), # start
    lambda x, y: (-y,  x), # rotations 90,180,270
    lambda x, y: (-x, -y),
    lambda x, y: ( y, -x),
    lambda x, y: ( x, -y), # flips vert/horiz/2x diag
    lambda x, y: (-x,  y),
    lambda x, y: ( y,  x),
    lambda x, y: (-y, -x),
]

if len(sys.argv) > 2: known, v = { '1': (11,20), '2': (10,22), '3': (12,20) }, '7'
else:                 known, v = { '1': (47,30), '2': (29,59), '3': (56,35) }, '2026'

dxdy = lambda p: (ncoord[p][0]-known[p][0], ncoord[p][1]-known[p][1])

for t in transforms:
    ncoord = { p: t(*coord[p]) for p in coord }
    if len(set([dxdy(p) for p in known])) == 1:
        print(f"p2: {v}={ncoord[v][0]-dxdy('1')[0]},{ncoord[v][1]-dxdy('1')[1]}")
        break
