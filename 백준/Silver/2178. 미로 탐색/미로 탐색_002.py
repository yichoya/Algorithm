import sys
from collections import deque

n, m = map(int, sys.stdin.readline().split())
board = [list(map(int, sys.stdin.readline().strip())) for _ in range(n)]

visited = [[0] * m for _ in range(n)]
dxy = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def bfs(r, c):
    q = deque([(r, c)])
    visited[r][c] = 1

    while q:
        x, y = q.popleft()
        if x == n - 1 and y == m - 1:
            print(visited[x][y])
            break

        for i in range(4):
            nx, ny = x + dxy[i][0], y + dxy[i][1]
            if 0 <= nx < n and 0 <= ny < m:
                if board[nx][ny] == 1 and visited[nx][ny] == 0:
                    visited[nx][ny] = visited[x][y] + 1
                    q.append((nx, ny))

bfs(0, 0)