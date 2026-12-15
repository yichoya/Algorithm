import sys
from collections import deque

n, m = map(int, sys.stdin.readline().split())
truth_info = list(map(int, input().split()))
truth_known = [False] * (n + 1)
q = deque()

for i in truth_info[1:]:
    truth_known[i] = True
    q.append(i)

party = []
graph = [[] for _ in range(n + 1)]
for party_num in range(m):
    tmp = list(map(int, sys.stdin.readline().split()))
    party.append(tmp[1:])

    for person in tmp[1:]:
        graph[person].append(party_num)

while q:
    curr = q.popleft()

    for party_num in graph[curr]:
        for next_person in party[party_num]:
            if not truth_known[next_person]:
                truth_known[next_person] = True
                q.append(next_person)

ans = 0
for p in party:
    if not any(truth_known[person] for person in p):
        ans += 1
print(ans)