n, m = map(int, input().split())
dist = [[float('inf')] * n for i in range(n)]

for i in range(n):
    dist[i][i] = 0

for i in range(m):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    if w < dist[u][v]:
        dist[u][v] = w
        dist[v][u] = w

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

best_dist = float('inf')
best_city = 1

for i in range(n):
    max_d = max(dist[i])
    if max_d < best_dist:
        best_dist = max_d
        best_city = i + 1

print(best_city)

