int findMaxPathScore(int** edges, int edgesSize, int* edgesColSize, bool* online, int onlineSize, long long k) {
    int n = onlineSize, m = edgesSize;
    int* head = (int*)malloc(n * sizeof(int));
    int* nxt = (int*)malloc((m + 1) * sizeof(int));
    int* indeg = (int*)calloc(n, sizeof(int));
    int* order = (int*)malloc(n * sizeof(int));
    long long* dist = (long long*)malloc(n * sizeof(long long));

    for (int i = 0; i < n; i++) head[i] = -1;

    int low = 0, high = -1;
    for (int i = 0; i < m; i++) {
        int u = edges[i][0], v = edges[i][1];
        if (!online[u] || !online[v]) continue;
        nxt[i] = head[u];
        head[u] = i;
        indeg[v]++;
        if (edges[i][2] > high) high = edges[i][2];
    }

    /* Topological sort (Kahn's algorithm) */
    int front = 0, back = 0;
    for (int i = 0; i < n; i++)
        if (indeg[i] == 0) order[back++] = i;
    while (front < back) {
        int u = order[front++];
        for (int e = head[u]; e != -1; e = nxt[e]) {
            int v = edges[e][1];
            if (--indeg[v] == 0) order[back++] = v;
        }
    }

    /* Binary search on the minimum edge cost */
    int ans = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;

        for (int i = 0; i < n; i++) dist[i] = LLONG_MAX;
        dist[0] = 0;

        for (int i = 0; i < back; i++) {
            int u = order[i];
            if (dist[u] == LLONG_MAX) continue;
            for (int e = head[u]; e != -1; e = nxt[e]) {
                int v = edges[e][1], w = edges[e][2];
                if (w >= mid && dist[u] + w < dist[v])
                    dist[v] = dist[u] + w;
            }
        }

        if (dist[n - 1] != LLONG_MAX && dist[n - 1] <= k) {
            ans = mid;
            if (mid == high) break;   /* avoids overflow of mid + 1 */
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }

    free(head);
    free(nxt);
    free(indeg);
    free(order);
    free(dist);
    return ans;
}