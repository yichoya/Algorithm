import sys
from collections import deque

n, k = map(int, sys.stdin.readline().split())

MAX = 200001
visited = [False] * MAX
q = deque([(n, 0)])
visited[n] = True

while q:
    cur, time = q.popleft()
    if cur == k:
        print(time)
        break
    for nxt in (cur - 1, cur + 1, cur * 2):
        if 0 <= nxt < MAX and not visited[nxt]:
            visited[nxt] = True
            q.append((nxt, time + 1))