from utils.graph_loader import has_negative_edge, convert_adjlist_to_edges
from graphs.dijkstra import dijkstra
from graphs.bellman_ford import bellman_ford

def run_shortest_path(graph, source):
    print("Input Graph:", graph)

    # check for negative edges
    if has_negative_edge(graph):
        print("\nGraph contains negative edge → Using Bellman-Ford algorithm.\n")

        edges = convert_adjlist_to_edges(graph)
        n = len(graph)

        dist, has_cycle, cycle_edge = bellman_ford(edges, n, source)

        if has_cycle:
            print(f"Negative cycle detected on edge: {cycle_edge[0]} → {cycle_edge[1]}")
        else:
            print("Shortest distances from source:")
            for v, d in enumerate(dist):
                print(f"Vertex {v} : {d}")

    else:
        print("\nGraph contains no negative edges → Using Dijkstra’s algorithm.\n")
        dist = dijkstra(graph, source)
        print("Shortest distances from source:")
        for v, d in enumerate(dist):
            print(f"Vertex {v} : {d}")


# Example graph
if __name__ == "__main__":
    # Dijkstra (No Negative Edges)
    # graph = {
    #     0: [(1, 4), (2, 7)],
    #     1: [(3, 5)],
    #     2: [(3, 2)],
    #     3: [(4, 1)],
    #     4: []
    # }
    # Bellman-Ford (Negative Edge, No Cycle)
    graph = {
        0: [(1, 5)],
        1: [(2, -3)],
        2: [(0, 1)]
    }

    #Negative Cycle Detection
    # graph = {
    #     0: [(1, 1)],
    #     1: [(2, -1)],
    #     2: [(1, -1)]  # creates a cycle: 1 → 2 → 1
    # }

    run_shortest_path(graph, source=0)
