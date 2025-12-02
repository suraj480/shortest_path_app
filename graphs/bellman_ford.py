def bellman_ford(edges, n, source):
    dist = [float('inf')] * n
    dist[source] = 0

    # Relax edges (n - 1) times
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break

    # Detect negative cycle
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None, True, (u, v)  # return cycle edge

    return dist, False, None
