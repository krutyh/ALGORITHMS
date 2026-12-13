#include <iostream>
#include <vector>
#include <queue>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int num;
    if (!(cin >> num)) return 0;

    int inf = 2009000999;

    for (int t = 0; t < num; t++) {
        int n, m;
        cin >> n >> m;

        vector<vector<pair<int, int>>> graph(n);
        for (int i = 0; i < m; i++) {
            int u, v, w;
            cin >> u >> v >> w;
            graph[u].push_back({v, w});
            graph[v].push_back({u, w});
        }

        int start;
        cin >> start;

        vector<int> dist(n, inf);
        dist[start] = 0;

        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
        pq.push({0, start});

        while (!pq.empty()) {
            int d = pq.top().first;
            int v = pq.top().second;
            pq.pop();

            if (d > dist[v]) continue;

            for (auto edge : graph[v]) {
                int to = edge.first;
                int w = edge.second;
                if (dist[v] + w < dist[to]) {
                    dist[to] = dist[v] + w;
                    pq.push({dist[to], to});
                }
            }
        }

        for (int i = 0; i < n; i++) {
            cout << dist[i] << " ";
        }
        cout << "\n";
    }

    return 0;
}


