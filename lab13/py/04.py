n = int(input())
a = list(map(int, input().split()))

a = [0] + a

res = []
kab = 1

while a[kab] != 0:
    res.append(kab)
    kab = a[kab]

res.append(kab)

for i in range(len(res) - 2, -1, -1):
    res.append(res[i])

print(*res)
