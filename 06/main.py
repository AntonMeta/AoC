import copy
with open("input.txt") as f:
    inst = f.read().splitlines()

 # part 1

con = {}
for line in inst:
    a, r = line.split("-")
    a = int(a)
    for x in r.split(","):
        x = int(x)
        con.setdefault(a, set()).add(x)
        con.setdefault(x, set()).add(a)

con2 = copy.deepcopy(con)
while len(con) > 1:
    side = []
    for x in con:
        if len(con[x]) <4:
            side.append(x)
    for x in side:
        for u in con[x]:
            con[u].discard(x)
        del con[x]
print(*con)

 # part 2

from collections import deque

def bfs(start, graph):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

graph = con2

corners = [n for n in graph if len(graph[n]) == 2]
A = corners[0]
dA = bfs(A, graph)
others = [c for c in corners if c != A]
opposite = max(others, key=lambda c: dA[c])
B = next(c for c in others if c != opposite)
dB = bfs(B, graph)
w = dA[B]

local = {}
for n in graph:
    x = (dA[n] - dB[n] + w) // 2
    y = (dA[n] + dB[n] - w) // 2
    local[n] = (x, y)

transforms = [
    lambda x, y: (x, y),  lambda x, y: (-x, y),
    lambda x, y: (x, -y), lambda x, y: (-x, -y),
    lambda x, y: (y, x),  lambda x, y: (-y, x),
    lambda x, y: (y, -x), lambda x, y: (-y, -x),
]
targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

for t in transforms:
    tx, ty = t(*local[1])
    dx, dy = targets[1][0] - tx, targets[1][1] - ty
    if all((t(*local[k])[0] + dx, t(*local[k])[1] + dy) == targets[k] for k in targets):
        x, y = t(*local[2026])
        print(f"{x + dx},{y + dy}")
        break