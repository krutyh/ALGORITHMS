n = int(input())
dist = []
for i in range(n):
    dist.append(list(map(int, input().split())))

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

neg_cycle = False
for i in range(n):
    if dist[i][i] < 0:
        neg_cycle = True

if neg_cycle:
    print(-1)
else:
    ans = float('inf')
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] < ans:
                ans = dist[i][j]
    print(ans)
