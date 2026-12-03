import sys
from collections import deque

n = int(sys.stdin.readline().rstrip())
board = [list(map(int, sys.stdin.readline().split())) for _ in range(n)]

start_x, start_y = 0, 0
for i in range(n):
    for j in range(n):
        if board[i][j] == 9:
            board[i][j] = 0
            start_x, start_y = i, j

sz = 2
dxy = [(-1, 0), (0, -1), (0, 1), (1, 0)]
eat = 0
ans = 0

while 1:  #물고기 먹고 이동
    dist = [[-1] * n for _ in range(n)]
    dist[start_x][start_y] = 0
    q = deque([(start_x, start_y)])
    fish_list = deque()

    while q:  #먹을 수 있는 물고기 탐색
        x, y = q.popleft()
        for i in range(4):
            nx, ny = x + dxy[i][0], y + dxy[i][1]
            if 0 <= nx < n and 0 <= ny < n and dist[nx][ny] == -1:
                if board[nx][ny] <= sz:  #이동할 수 있는칸
                    q.append((nx, ny))
                    dist[nx][ny] = dist[x][y] + 1
                    if 0 < board[nx][ny] < sz:  #먹을 수 있는 칸
                        fish_list.append((dist[nx][ny], nx, ny))

    if not fish_list:
        break

    d, fx, fy = min(fish_list)
    ans += d
    start_x, start_y = fx, fy
    board[fx][fy] = 0
    eat += 1

    if eat == sz:
        sz += 1
        eat = 0

print(ans)