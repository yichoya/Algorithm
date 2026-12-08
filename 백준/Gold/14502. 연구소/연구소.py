import sys, copy
from itertools import combinations
from collections import deque

n, m = map(int, sys.stdin.readline().split())
board = [list(map(int, sys.stdin.readline().split())) for _ in range(n)]

dxy = [(0, 1), (1, 0), (0, -1), (-1, 0)]
ans = 0

def bfs(r, c, board_tmp):
    q = deque()
    q.append((r, c))

    while q:
        x, y = q.popleft()
        for i in range(4):
            nx, ny = x + dxy[i][0], y + dxy[i][1]
            if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny] and board_tmp[nx][ny] == 0:
                board_tmp[nx][ny] = 2
                q.append((nx, ny))
                visited[nx][ny] = True

empty = []
for i in range(n):
    for j in range(m):
        if board[i][j] == 0:
            empty.append((i, j))

for comb in combinations(empty, 3):
    board_tmp = copy.deepcopy(board)
    for r, c in comb:
        board_tmp[r][c] = 1

    visited = [[False] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if board_tmp[i][j] == 2 and not visited[i][j]:
                bfs(i, j, board_tmp)
                visited[i][j] = True

    cnt = 0
    for x in range(n):
        for y in range(m):
            if board_tmp[x][y] == 0:
                cnt += 1
    ans = max(ans, cnt)

print(ans)