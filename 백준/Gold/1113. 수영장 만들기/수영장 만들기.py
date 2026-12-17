import sys
from collections import deque

n, m = map(int, sys.stdin.readline().split())
pool = [[0] * (m + 2)]
for _ in range(n):
    pool.append([0] + list(map(int, sys.stdin.readline().strip())) + [0])
pool.append([0] * (m + 2))

ans = 0
for h in range(2, 10):
    visited = [[False] * (m + 2) for _ in range(n + 2)]
    q = deque([(0, 0)])
    visited[0][0] = True
    while q:
        x, y = q.popleft()
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < n + 2 and 0 <= ny < m + 2 \
               and not visited[nx][ny] and pool[nx][ny] < h:
                visited[nx][ny] = True
                q.append((nx, ny))

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if pool[i][j] < h and not visited[i][j]:
                ans += 1

print(ans)