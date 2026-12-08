import sys

seed, start, length = [ s.strip().split(': ')[1] for s in open(sys.argv[1]).readlines() ]
start, length = int(start), int(length)

def seedpos(seed, pos):
    n, size = 0, len(seed)
    while size < pos:
        n += 1; size += n
    while n:
        size -= n
        if pos > size: pos = 2*n - (pos - size)
        n -= 1
    return seed[pos - 1]

print("p1:", ''.join(seedpos(seed, a) for a in range(start, start + length)))
print("p2:", ''.join(seedpos(seed, a) for a in range(start + 100000000000000, start + 100000000000000 + length)))