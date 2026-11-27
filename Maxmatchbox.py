import sys, math
data = sys.stdin.read().strip().split()
if not date:
    sys.exit(0)
it = iter(data)
n = int(next(it))
pts = []
for _ in range(n):
   x = float(next(it)); y = float(next(it))
   pts.append((x, y))
   
def signed_area(poly):
    a = 0.0
    m = len(poly)
    for i in range(m):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % m]
        a += x1 * y2 -x2 * y1
    return a / 2.0