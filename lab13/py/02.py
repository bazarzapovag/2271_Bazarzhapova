n = int(input())
names = []
for i in range(n):
    names.append(input())

res = []
for i in range(1, n - 1):
    if names[i - 1] == names[i + 1]:
        res.append(i + 1)

if len(res) == 0:
    print(-1)
else:
    print(*res)
