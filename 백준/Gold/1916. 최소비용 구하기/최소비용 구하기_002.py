import sys, heapq

n = int(sys.stdin.readline().strip())
m = int(sys.stdin.readline().strip())
route = [[] for _ in range(n + 1)]
for _ in range(m):
    s, e, c = map(int, sys.stdin.readline().split())
    route[s].append((e, c))
start, dest = map(int, sys.stdin.readline().split())

def dijkstra(cur):
    q = []
    heapq.heappush(q, (0, cur))
    cost[cur] = 0

    while q:
        c, now = heapq.heappop(q)
        if cost[now] < c:
            continue

        for nxt, edge_cost in route[now]:
            tmp = c + edge_cost

            if tmp < cost[nxt]:
                cost[nxt] = tmp
                heapq.heappush(q, (tmp, nxt))

INF = int(1e9)
cost = [INF] * (n + 1)
dijkstra(start)
print(cost[dest])