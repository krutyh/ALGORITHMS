n = int(input())
a = []
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

start, end = map(int, input().split())
start -= 1
end -= 1

dist = [-1] * n
parent = [-1] * n
dist[start] = 0
q = [start]
head = 0

while head < len(q):
    v = q[head]
    head += 1
    for to in range(n):
        if a[v][to] == 1 and dist[to] == -1:
            dist[to] = dist[v] + 1
            parent[to] = v
            q.append(to)

if dist[end] == -1:
    print(-1)
elif dist[end] == 0:
    print(0)
else:
    print(dist[end])
    path = []
    curr = end
    while curr != -1:
        path.append(curr + 1)
        curr = parent[curr]
    path.reverse()
    print(*path)
