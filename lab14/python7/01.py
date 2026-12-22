n = int(input())
temp = list(map(int, input().split()))

max_ott = 0
ottepel = 0

for t in temp:
    if t > 0:
        ottepel += 1
        max_ott =max(max_ott, ottepel)
    else:
        ottepel =0

print(max_ott)
