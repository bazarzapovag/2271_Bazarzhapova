n, m = map(int, input().split())

a = []
for _ in range(n):
    row = list(map(int, input().split()))
    a.append(row)

for j in range(m):
    for i in range(n):
        print(a[i][j], end=" ")
    print()
