n = int(input())
a = []
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

ok = True
for i in range(n):
    if a[i][i] != 0:
        ok = False
    for j in range(n):
        if a[i][j] != a[j][i]:
            ok = False

if ok:
    print("YES")
else:
    print("NO")
