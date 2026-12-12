import sys, collections, heapq

rooms, maps = {}, {}
for block in open(sys.argv[1]).read().strip().split('\n\n\n'):
    title, a, b = block.split('\n\n')
    name = title.split('"')[1]
    rooms[name], maps[name] = a.split(), b.split()

def paths(grid, size):
    doors = { p for p in grid if p.real in (0,size-1) or p.imag in (0,size-1) }
    dist = collections.defaultdict(dict)
    for start in doors:
        todo, best, order = [(0,0,start)], {start:0}, 0
        while todo:
            d, _, p = heapq.heappop(todo)
            if d > best[p]: continue
            if p in doors and p != start: dist[start][p] = d
            for q,w in grid[p].items():
                if q in best and best[q] <= d+w: continue
                best[q], order = d+w, order+1
                heapq.heappush(todo, (d+w,order,q))
    return dist

def mundane(rows):
    floor = { complex(c,r) for r,s in enumerate(rows) for c,ch in enumerate(s) if ch == '.' }
    grid = { p:{q:1 for q in (p-1,p+1,p-1j,p+1j) if q in floor} for p in floor }
    return paths(grid, len(rows))

def expand(rows, size):
    grid = {}
    for r,s in enumerate(rows):
        for c,ch in enumerate(s):
            offset = complex(c,r)*size
            for p,adj in dist[ch].items():
                grid[p+offset] = {q+offset:w for q,w in adj.items()}

    for p in grid:
        for q in (p+1,p+1j):
            if q in grid: grid[p][q] = grid[q][p] = 1
    return paths(grid, size*len(rows))

dist = {ch:mundane(rows) for ch,rows in maps.items()}
size = len(maps['T'])
for _ in range(9): 
    dist = {ch:expand(rows,size) for ch,rows in rooms.items()}
    size *= len(rooms['T'])

print("p1:", min(w for p,adj in dist['T'].items() if p.real == 0
                   for q,w in adj.items() if q.real == size-1))
