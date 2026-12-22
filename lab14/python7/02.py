n, m = map(int, input().split())

k = list(range(1, n + 1))

for _ in range(m):
    a, b = map(int, input().split())
    a -= 1
    b -= 1
    k[a],k[b] = k[b],k[a]

print(*k)
