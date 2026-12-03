import sys, itertools

trees = { (x,y) for y, line in enumerate(open(sys.argv[1]).readlines()) for x, c in enumerate(line.strip()) if c == '#' }

H, W = max(y for x,y in trees)+1, max(x for x,y in trees)+1

p1 = p2 = 0
for x,y in trees:
    for d in range(1, H-y + W-x):
        if d <= min(H-y, W-x) and (x+d,y) in trees and (x,y+d) in trees and (x+d,y+d) in trees:
            p1 += 1
        for dx in range(d):
            dy = d - dx
            if (x+dx,y+dy) in trees and (x-dy,y+dx) in trees and (x+dx-dy,y+dy+dx) in trees :
                p2 += 1
                # print(f"{d=};{dx},{dy}: {x},{y} -> {x+dx},{y+dy} -> {x-dy},{y+dx} -> {x+dx-dy},{y+dy+dx}")

print("p1:", p1)
print("p2:", p2)