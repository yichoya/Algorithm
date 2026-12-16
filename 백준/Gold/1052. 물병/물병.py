import sys

n, k = map(int, sys.stdin.readline().split())

def pour(n):
    cnt, cur = 0, 1
    smallest = 0
    while n > 0:
        if n % 2 == 1:
            cnt += 1
            if smallest == 0:
                smallest = cur
        n //= 2
        cur *= 2
    return cnt, smallest

ans = 0
while 1:
    cnt, min_bottle = pour(n)
    if cnt <= k:
        break
    n += min_bottle
    ans += min_bottle

print(ans)