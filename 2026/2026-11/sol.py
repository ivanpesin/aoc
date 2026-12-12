import sys,re 

data = [s.strip() for s in open(sys.argv[1]).readlines()]

OPS = {
    '+': lambda a,b: a+b,
    '-': lambda a,b: a-b
}

acc = int(sys.argv[2])

for s in data:
    _, _, a, op, b, *cond = s.split()

    if cond: 
        _, _, cmp, c = cond
        if    cmp == '>' and not acc > int(c): continue
        elif  cmp == '<' and not acc < int(c): continue

    if a == 'acc': acc = OPS[op](acc,int(b))
    else:          acc = OPS[op](int(a),acc)        

print("p1:", acc)

def merge(ranges):
    result = []

    for lo, hi in sorted(ranges):
        if lo > hi: continue
        if result and lo <= result[-1][1] + 1:
            a, b = result[-1]; result[-1] = (a, max(b, hi))
        else: result.append((lo, hi))

    return result

ranges = [(2026, 2026)]
for s in reversed(data):
    _, _, a, op, b, *cond = s.split()
    n = int(b if op == '+' else a)

    prev = []
    for lo, hi in ranges:
        if op == '+': x, y = lo - n, hi - n
        else:         x, y = n - hi, n - lo

        if cond:
            _, _, cmp, c = cond; c = int(c)

            if cmp == '<':
                prev.append((max(lo, c), hi))
                y = min(y, c-1)
            else:
                prev.append((lo, min(hi, c)))
                x = max(x, c+1)
        prev.append((x, y))
    ranges = merge(prev)

print("p2:",sum(hi-lo+1 for lo, hi in ranges))