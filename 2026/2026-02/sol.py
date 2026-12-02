import sys, pprint, itertools

wp = { c:i for i,c in enumerate('roygbv') }

def dist(start, end):
    if end == start: return len(wp)
    if end > start : return end - start
    return len(wp) - start + end

def maxorder(lst):
    cur, points, reordered = 'r', set(lst + 'r'), 'r' * lst.count('r')
    pair_dist = sorted([ (dist(wp[a], wp[b]),a+b) for a,b in itertools.permutations(points, 2) ], reverse=True)
    while pair_dist:
        new = None
        for i, (d, p) in enumerate(pair_dist):
            if cur == p[0]:
                new = p[1]
                break
        pair_dist = [ (d, p) for d, p in pair_dist if cur not in p ]
        cur, reordered = new, reordered + new * lst.count(new)
    return reordered

for steps in open(sys.argv[1], 'r').readlines():
    for part, data in (('p1', steps.strip()), ('p2', maxorder(steps.strip()))):
        pos, d = 0, 0
        for s in data:
            d += dist(pos, wp[s])
            pos = wp[s]
        print(f"{part}:", d)
