n = int(input())
v = list(map(int, input().split()))

m = min(v)
k = v.index(m)

res = 0
for i in range(k):
    res += v[i] - m

print(res)
