import sys

k, n = map(int, sys.stdin.readline().split())
cables = [int(sys.stdin.readline()) for _ in range(k)]

ans = -12345
cables.sort()
l, r = 1, cables[-1]
while l <= r:
    mid = (l + r) // 2
    cnt = 0
    for c in cables:
        cnt += (c // mid)

    if cnt >= n:
        ans = max(ans, mid)
        l = mid + 1
    else:
        r = mid - 1

print(ans)