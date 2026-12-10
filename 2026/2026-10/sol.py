import sys, pprint, collections, math, heapq

areas = []
for block in open(sys.argv[1]).read().split('\n\n'):
    areas.append({ complex(col,row):ch for row,s in enumerate(block.split()) for col,ch in enumerate(s.strip()) })

def show(grid):
    COLS, ROWS = int(max(a.real for a in grid))+1, int(max(a.imag for a in grid))+1
    for r in range(ROWS):
        for c in range(COLS):
            print(f"{grid[complex(c,r)]}", end="")
        print()

def bfs(grid, start):
    todo, seen, dist = collections.deque([(0,start)]), {start}, {start:0}
    while todo:
        d,p = todo.popleft()
        for q in [ p-1j, p+1j, p-1, p+1 ]:
            if q in seen or grid[q] in '#': continue
            todo.append((d+1,q)); seen.add(q)
            dist[q]=d+1
    return dist

def broadcast(grid, start, shelters):

    dist = {}
    for shelter in shelters: dist |= bfs(grid, shelter)

    order = 0
    todo, best = [(max(dist[p] for p in start), 0, order, start)], {start: 0}
    while todo:
        dleft, d, _, pos = heapq.heappop(todo)

        if d > best[pos]: continue
        if all(p in shelters for p in pos): return d

        for offset in ( -1j, +1j, -1, +1 ):
            npos = []
            for p in pos:
                q = p+offset
                npos.append(q if q in grid and grid[q] != '#' else p)
            npos = tuple(npos)

            if npos in best and d+1 >= best[npos]: continue

            best[npos], order = d+1, order + 1
            dleft = max(dist[p] for p in npos)
            heapq.heappush(todo, (d+1 + dleft, d+1, order, npos))
    raise 



part1, part2 = [], []
for n, grid in enumerate(areas):
    robots   = tuple( p for p in grid if grid[p] == '@' )
    shelters = tuple( p for p in grid if grid[p] == 'S' )

    part1.append(0)
    part2.append(broadcast(grid, robots, shelters))

    for r in robots:
        dist = bfs(grid, r)
        dshelter = [ d for d in dist if grid[d] == 'S' ][0]
        part1[n] += dist[dshelter]

print("p1:", math.prod(part1))
print("p2:", math.prod(part2))