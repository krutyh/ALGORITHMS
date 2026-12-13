n = int(input())
a = []
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

sources = []
sinks = []

for i in range(n):
    in_deg = 0
    out_deg = 0
    for j in range(n):
        in_deg += a[j][i]
        out_deg += a[i][j]
    if in_deg == 0:
        sources.append(i + 1)
    if out_deg == 0:
        sinks.append(i + 1)

print(len(sources))
for x in sources:
    print(x)

print(len(sinks))
for x in sinks:
    print(x)
