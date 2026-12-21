"""Demo entry point for the graph module."""

from graph.graph import Graph
from graph.utils.minimum_spanning_tree import find_mst
from graph.utils.path import dijkstra, find_path
from graph.weight_graph import WeightGraph


def main() -> None:
    """Run sample demonstrations of graph algorithms."""
    # 1. Shortest path by BFS
    print("\n===== [Shortest Path by BFS] =====")
    sample_adj_list = {1: [2, 3], 2: [], 3: [4, 5], 4: [], 5: []}
    g = Graph(sample_adj_list)
    start, end = 1, 5
    _, path = find_path(g, start, end, method="bfs")
    print(f"Shortest path from {start} to {end}: {path}")

    # 2. Shortest path by Dijkstra
    print("\n===== [Shortest Path by Dijkstra] =====")
    sample_edge_list = [(1, 2, 1), (2, 5, 4), (1, 5, 7)]
    wg = WeightGraph(sample_edge_list)
    cost, path = dijkstra(wg, start, end)
    print(f"Shortest path from {start} to {end}: {path} (cost = {cost})")

    # 3. Euler path / circuit by Hierholzer
    print("\n===== [Euler Path / Circuit] =====")
    euler_adj_list = {1: [2, 3], 2: [1, 3], 3: [1, 2]}
    eg = Graph(euler_adj_list)
    euler_kind, trail = eg.euler_path_circuit()
    print(f"Euler {euler_kind}: {trail}")

    # 4. Minimum Spanning Tree by Kruskal & Prim (with required edges)
    print("\n===== [MST by Kruskal & Prim] =====")
    mst_edges_input = [(1, 2, 1), (2, 5, 4), (1, 5, 7)]
    mst_graph = WeightGraph(mst_edges_input)
    k_cost, k_mst = find_mst(mst_graph, method="kruskal", required_edges=[(2, 5)])
    p_cost, p_mst = find_mst(mst_graph, method="prim", start=1, required_edges=[(2, 5)])
    print(f"Kruskal MST: {k_mst} (total cost = {k_cost})")
    print(f"Prim MST:    {p_mst} (total cost = {p_cost})")


if __name__ == "__main__":
    main()
