n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

dist = [[-1] * (n + 1) for i in range(n + 1)]
parent = [[None] * (n + 1) for i in range(n + 1)]

dist[x1][y1] = 0
q = [(x1, y1)]
head = 0

dx = [-2, -2, -1, -1, 1, 1, 2, 2]
dy = [-1, 1, -2, 2, -2, 2, -1, 1]

while head < len(q):
    x, y = q[head]
    head += 1
    for i in range(8):
        nx = x + dx[i]
        ny = y + dy[i]
        if 1 <= nx <= n and 1 <= ny <= n and dist[nx][ny] == -1:
            dist[nx][ny] = dist[x][y] + 1
            parent[nx][ny] = (x, y)
            q.append((nx, ny))

print(dist[x2][y2])
path = []
curr = (x2, y2)
while curr is not None:
    path.append(curr)
    curr = parent[curr[0]][curr[1]]

path.reverse()
for x, y in path:
    print(x, y)
