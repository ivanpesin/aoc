import sys

grid = { complex(col,row):c for row, s in enumerate(open(sys.argv[1]).readlines())
                            for col, c in enumerate(s.strip()) }

COLS, ROWS = max((int(p.real)+1, int(p.imag)+1) for p in grid)
OFFSETS    = { 'N':-1j, 'S':1j, 'W': -1, 'E':1 }
SIDES      = { offset: side for side, offset in OFFSETS.items() }
SHAPE      = { 'NS':'|', 'NW':'J', 'EN':'L', 'EW':'-', 'ES':'F', 'SW':'7' }
LINKED     = { 'N':'F7|', 'S':'LJ|', 'W':'FL-', 'E':'J7-' }
COST       = { '|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13 }
EXITS      = { pipe:tuple(OFFSETS[s] for s in sides) for sides,pipe in SHAPE.items() }

goal = sum(c != '#' for c in grid.values())

def show(grid):
    print('---')
    for r in range(ROWS):
        for c in range(COLS):
            print(grid[complex(c,r)].translate(str.maketrans('-|LJ7F', '─│└┘┐┌')),end='')
        print()

def other_end(prev,cur):
    size = 2 
    while grid[cur] != '.':
        nextp = next(cur+d for d in EXITS[grid[cur]] if cur+d != prev)
        prev,cur = cur,nextp
        size += 1
    return cur,size

def shape(p,part2=False):
    adj = { side:grid[p+offset] for side, offset in OFFSETS.items() if p+offset in grid and grid[p+offset] in LINKED[side]+'.' }

    if part2: #drop options that lead to shirt loops
        for side,pipe in list(adj.items()):
            if pipe == '.': continue
            end,size = other_end(p,p+OFFSETS[side])
            closing_trace = SIDES.get(end-p)
            if closing_trace in adj and size < goal: del adj[closing_trace]

    if len(adj) == 2: return SHAPE[ ''.join(sorted(adj)) ], True
    for a in adj:
        for b in adj:
            if a == b: continue
            if adj[a] in LINKED[a] and adj[b] in LINKED[b]:
                return SHAPE[ ''.join(sorted(a+b)) ], True
    return grid[p], False

show(grid)
for part in (1,2):
    todo = True
    while todo:
        todo = False
        for p in grid:
            if grid[p] != '.': continue
            grid[p], changed = shape(p,part == 2)
            todo |= changed
    show(grid)

    cost = sum(COST[c] * (1 + int(p.imag) + int(p.real)*1000) for p,c in grid.items() if c in COST)
    print(f'p{part}: {cost}')
