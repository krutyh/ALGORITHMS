n, s, t = map(int, input().split())
s -= 1
t -= 1

graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))

dist = [[float('inf')] * n for i in range(n)]
for i in range(n):
    for j in range(n):
        if graph[i][j] != -1:
            dist[i][j] = graph[i][j]
    dist[i][i] = 0

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

if dist[s][t] == float('inf'):
    print(-1)
else:
    print(dist[s][t])
