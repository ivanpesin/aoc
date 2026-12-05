import sys, itertools

data = [ s.strip() for s in open(sys.argv[1]).readlines() ]

def cost(s):
    for i in range(1,len(s)+1):
        chunks = [ s[j:j+i] for j in range(0, len(s), i) ] # split into chunks of length i
        # pad the last chunk with '?' if it's shorter than i
        # if len(chunks[-1]) < i: chunks[-1] = chunks[-1] + '?' * (i - len(chunks[-1]))
        for j in range(i):
            chars = set(chunk[j] for chunk in chunks) - {'?'}
            if len(chars) > 1: break # if col has more than 1 char, then it's invalid
        else:
            return i
    raise Exception(f"no cost for {s=}")

print("p1:", sum(cost(s) for s in data))
print("p2:", cost(''.join(data)))

