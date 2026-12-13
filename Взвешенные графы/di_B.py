import sys
import heapq
from array import array

def dijkstra(n, head, to, weight, nxt, start):
    INF = 2009000999
    dist = [INF] * n
    dist[start] = 0
    pq = [start]
    
    while pq:
        val = heapq.heappop(pq)
        u = val & 65535
        cur_dist = val >> 16
        if cur_dist > dist[u]:
            continue
        e = head[u]
        while e != -1:
            v = to[e]
            new_dist = cur_dist + weight[e]
            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist << 16) | v)
            e = nxt[e]
            
    return dist

lines = (line for line in sys.stdin if line.strip())
first = next(lines, None)
if first:
    num = int(first)
    for _ in range(num):
        n, m = map(int, next(lines).split())
        head = array('i', [-1]) * n
        to = array('i', [0]) * (2 * m)
        weight = array('i', [0]) * (2 * m)
        nxt = array('i', [0]) * (2 * m)
        
        edge_idx = 0
        for _ in range(m):
            u, v, w = map(int, next(lines).split())
            to[edge_idx] = v
            weight[edge_idx] = w
            nxt[edge_idx] = head[u]
            head[u] = edge_idx
            edge_idx += 1
            
            to[edge_idx] = u
            weight[edge_idx] = w
            nxt[edge_idx] = head[v]
            head[v] = edge_idx
            edge_idx += 1
            
        start = int(next(lines))
        print(*dijkstra(n, head, to, weight, nxt, start))


