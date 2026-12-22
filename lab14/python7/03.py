n, m = map(int, input().split())
k = list(map(int,input().split()))

mat= [[0] *n for _ in range(n)]

for i in range(m - 1):
    a = k[i] - 1
    b = k[i + 1] - 1
    mat[a][b] = 1
    mat[b][a] = 1

for row in mat:
    print(*row)
