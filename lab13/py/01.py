n = int(input())
heights = list(map(int, input().split()))

for i, h in enumerate(heights, start=1):
    if h >= 270:
        print(f"Crash {i}")
        break
else:
    print("No crash")
