import math

w, h, s = map(int, input().split())
n = int(input())
strips = {}

for _ in range(n):
    x, y = map(int, input().split())
    k = x // s
    if k not instrips:
        strips[k] = []
    strips[k].append((x, y))
route = []

for k in sorted(strips.keys()):
    points = strips[k]
    if k % 2 == 0:
        points.sort(key=lambda p: (p[1], p[0]))
    else:
        points.sort(key=lambda p: (-p[1], p[0]))
        
    route.extend(points)

dist = 0.0
for i in range(1, len(route)):
    x1, y1 = route[i - 1]
    x2, y2 = route[i]
    dist += math.hypot(x2 - x1, y2 - y1)

print(dist)
