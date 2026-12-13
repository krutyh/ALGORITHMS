n = int(input())
a = []
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

color = [0] * n
has_cycle = False

def dfs(v):
    global has_cycle
    color[v] = 1
    for to in range(n):
        if a[v][to] == 1:
            if color[to] == 1:
                has_cycle = True
            elif color[to] == 0:
                dfs(to)
    color[v] = 2

for i in range(n):
    if color[i] == 0:
        dfs(i)

if has_cycle:
    print(1)
else:
    print(0)
