n = int(input())
num = list(map(int,input().split()))

max = num[0]
cnt = 1

for i in range(n):
    if i >0:
        if num[i] > max:
            max =num[i]
            cnt = 1
        elif num[i] ==max:
            cnt += 1
    print(max, cnt, end=" ")
