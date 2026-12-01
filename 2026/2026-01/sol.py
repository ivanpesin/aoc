
import sys, math, collections

freq = [ a[0] for a in collections.Counter(map(int, open(sys.argv[1], 'r').readlines())).most_common() ]

print( "p1:", math.prod(freq[:3]) )
print( "p2:", math.prod(freq[-3:]) )
