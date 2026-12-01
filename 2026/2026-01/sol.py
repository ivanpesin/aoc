
import sys, math, collections

c = collections.Counter(map(int, open(sys.argv[1], 'r').readlines()))
print( "p1:", math.prod([ a[0] for a in c.most_common(3) ]) )
print( "p2:", math.prod([ a[0] for a in c.most_common()[::-1][:3] ]) )
