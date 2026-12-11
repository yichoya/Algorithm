import sys

n, m = map(int, sys.stdin.readline().rstrip().split())
memory = list(map(int, sys.stdin.readline().rstrip().split()))
cost = list(map(int, sys.stdin.readline().rstrip().split()))

total = sum(cost)  # 모든 앱을 끌 때의 비용
dp = [0] * (total + 1)  #dp[i]: 비용이 i일 때 확보할 수 있는 최대 메모리

for mem, c in zip(memory, cost):
    for j in range(total, c - 1, -1):
        dp[j] = max(dp[j], dp[j - c] + mem)

for j in range(total + 1):
    if dp[j] >= m:
        print(j)
        break