n, s = map(int, input().split())
a = []
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

used = [False] * n

def dfs(v):
    used[v] = True
    cnt = 1
    for to in range(n):
        if a[v][to] == 1 and not used[to]:
            cnt += dfs(to)
    return cnt

print(dfs(s - 1))
