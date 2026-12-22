t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    s = n * m
    if s % 2 == 0 or n==1 or m==1:
        print(1)
    else:
        print(2)
