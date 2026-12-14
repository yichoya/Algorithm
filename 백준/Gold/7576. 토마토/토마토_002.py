import sys
from collections import deque

m, n = map(int, sys.stdin.readline().split())
box = [list(map(int, sys.stdin.readline().split())) for _ in range(n)]

dxy = [(0, 1), (1, 0), (0, -1), (-1, 0)]
visited = [[False] * m for _ in range(n)]
q = deque()

for r in range(n):
    for c in range(m):
        if box[r][c] == 1:
            q.append((r, c))
            visited[r][c] = True

while q:
    x, y = q.popleft()
    for i in range(4):
        nx, ny = x + dxy[i][0], y + dxy[i][1]
        if 0 <= nx < n and 0 <= ny < m:
            if box[nx][ny] == 0 and not visited[nx][ny]:
                box[nx][ny] = box[x][y] + 1
                q.append((nx, ny))
                visited[nx][ny] = True


ans = 0
for row in box:
    if 0 in row:
        print(-1)
        exit()
    ans = max(ans, max(row))
print(ans - 1)