# Shortest Path Application (Dijkstra + Bellman-Ford Auto Mode)

Features:
- If graph has NO negative edges → Runs Dijkstra using min-heap.
- If graph HAS negative edges → Runs Bellman-Ford.
- Detects negative cycles.
- Works for adjacency list or edge list.

Time Complexity:
- Dijkstra (Min-Heap): O((V + E) log V)
- Bellman-Ford: O(V * E)

Performance on Large Graphs (10³–10⁴ nodes):
- Dijkstra scales very efficiently due to log V factor.
- Bellman-Ford becomes slow for dense graphs because V*E can reach 10⁸–10⁹ operations.
