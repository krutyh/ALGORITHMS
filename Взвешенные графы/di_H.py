n = int(input())
a = []
for i in range(n):
    a.append(list(map(int, input().split())))

for k in range(n):
    for i in range(n):
        for j in range(n):
            if a[i][k] == 1 and a[k][j] == 1:
                a[i][j] = 1

for row in a:
    print(*row)
