import sys

n, k = map(int, sys.stdin.readline().split())
nums = list(map(int, sys.stdin.readline().split()))

ans = -12345
cnt = [0] * 100001
left = 0

for right in range(n):
    cur = nums[right]
    cnt[cur] += 1

    while cnt[cur] > k:
        cnt[nums[left]] -= 1
        left += 1

    ans = max(ans, right - left + 1)

print(ans)