n, m = map(int, input().split())
g = [[] for i in range(n + 1)]

for i in range(m):
    u, v = map(int, input().split())
    g[u].append(v)
    g[v].append(u)

if m != n - 1:
    print("NO")
else:
    used = [False] * (n + 1)
    stack = [1]
    used[1] = True
    cnt = 0
    while len(stack) > 0:
        v = stack.pop()
        cnt += 1
        for to in g[v]:
            if not used[to]:
                used[to] = True
                stack.append(to)
    if cnt == n:
        print("YES")
    else:
        print("NO")
