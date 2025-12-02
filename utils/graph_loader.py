def has_negative_edge(graph):
    for u in graph:
        for v, w in graph[u]:
            if w < 0:
                return True
    return False


def convert_adjlist_to_edges(graph):
    edges = []
    for u in graph:
        for v, w in graph[u]:
            edges.append((u, v, w))
    return edges
