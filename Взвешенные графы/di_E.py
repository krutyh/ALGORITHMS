n = int(input())
d, v = map(int, input().split())
r = int(input())

graph = {i + 1: [] for i in range(n)}
for i in range(r):
    u, t1, w, t2 = map(int, input().split())
    graph[u].append((t1, w, t2))

visited = [False] * (n + 1)
dist = [float('inf')] * (n + 1)
dist[d] = 0

for step in range(n):
    min_dist = float('inf')
    min_index = -1
    for i in range(1, n + 1):
        if not visited[i] and dist[i] < min_dist:
            min_dist = dist[i]
            min_index = i

    if min_index == -1:
        break

    visited[min_index] = True
    for t1, w, t2 in graph[min_index]:
        if dist[min_index] <= t1 and t2 < dist[w]:
            dist[w] = t2

if dist[v] == float('inf'):
    print(-1)
else:
    print(dist[v])
