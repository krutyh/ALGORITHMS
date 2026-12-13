import sys

data = sys.stdin.read().split()
n = int(data[0])
m = int(data[1])

edges = []
idx = 2
for i in range(m):
    u = int(data[idx])
    v = int(data[idx + 1])
    edges.append((u, v))
    idx += 2

perm = []
for i in range(n):
    perm.append(int(data[idx + i]))

pos = [0] * (n + 1)
for i in range(n):
    pos[perm[i]] = i

ok = True
for u, v in edges:
    if pos[u] >= pos[v]:
        ok = False

if ok:
    print("YES")
else:
    print("NO")
