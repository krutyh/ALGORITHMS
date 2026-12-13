n, m = map(int, input().split())
grid = []
for i in range(n):
    row = list(map(int, input().split()))
    grid.append(row)

dist = [[-1] * m for i in range(n)]
dist[0][0] = 0
q = [(0, 0)]
head = 0

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

while head < len(q):
    x, y = q[head]
    head += 1
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        if 0 <= nx < n and 0 <= ny < m:
            if grid[nx][ny] == 0 and dist[nx][ny] == -1:
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))

print(dist[n - 1][m - 1])
