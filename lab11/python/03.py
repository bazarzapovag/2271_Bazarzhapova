word = input().strip()
n = int(input())

d = {}
for _ in range(n):
    a = input().strip()
    b = input().strip()
    d[a] = b

for i in range(1, len(word)):
    left = word[:i]
    right = word[i:]
    if left in d and right in d:
        print(d[left] + d[right])
        break
