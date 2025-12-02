import heapq

def dijkstra(graph, source):
    # graph: adjacency list -> {u: [(v, w), ...]}
    n = len(graph)
    dist = [float('inf')] * n
    dist[source] = 0

    min_heap = [(0, source)]  # (distance, vertex)

    while min_heap:
        current_dist, u = heapq.heappop(min_heap)

        if current_dist > dist[u]:
            continue

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(min_heap, (dist[v], v))

    return dist
