import sys

t = int(sys.stdin.readline().rstrip())
for _ in range(t):
    n = int(sys.stdin.readline().rstrip())
    prices = list(map(int, sys.stdin.readline().split()))

    max_price = 0
    profit = 0
    for i in range(len(prices) - 1, -1, -1):
        # 현재 가격 > max인 경우
        if prices[i] > max_price:
            max_price = prices[i]
        else:
            profit += (max_price - prices[i])

    print(profit)