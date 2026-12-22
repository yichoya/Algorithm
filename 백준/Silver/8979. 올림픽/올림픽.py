import sys

n, target = map(int, sys.stdin.readline().split())
medals = []
for _ in range(n):
    num, g, s, b = map(int, sys.stdin.readline().split())
    medals.append((num, g, s, b))

medals.sort(key=lambda x: (-x[1], -x[2], -x[3]))
rank = 1
if medals[0][0] == target:
    print(1)
    exit(0)
for i in range(1, n):
    prev, cur = medals[i - 1], medals[i]
    if (prev[1], prev[2], prev[3]) != (cur[1], cur[2], cur[3]):
        rank = i + 1
    if cur[0] == target:
        print(rank)
        break