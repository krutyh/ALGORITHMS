import sys

data = sys.stdin.read().split()
n = int(data[0])
m = int(data[1])

g = [[] for i in range(n + 1)]
idx = 2
for i in range(m):
    u = int(data[idx])
    v = int(data[idx + 1])
    g[u].append(v)
    g[v].append(u)
    idx += 2

used = [False] * (n + 1)
comps = []

for i in range(1, n + 1):
    if not used[i]:
        comp = []
        stack = [i]
        used[i] = True
        while len(stack) > 0:
            v = stack.pop()
            comp.append(v)
            for to in g[v]:
                if not used[to]:
                    used[to] = True
                    stack.append(to)
        comps.append(comp)

print(len(comps))
for comp in comps:
    print(len(comp))
    print(*comp)
