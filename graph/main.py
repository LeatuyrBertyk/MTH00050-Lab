from graph.graph import Graph
from graph.utils.minimum_spanning_tree import find_mst
from graph.utils.path import dijkstra, find_path
from graph.weight_graph import WeightGraph

if __name__ == "__main__":
    print("=" * 10)
    SAMPLE_ADJ_LIST = {1: [2, 3], 2: [], 3: [4, 5], 4: [], 5: []}
    g = Graph(SAMPLE_ADJ_LIST)
    _, path = find_path(g, 1, 5, "bfs")
    print(path)

    print("\n")
    print("=" * 10)
    SAMPLE_EDGES_LIST = [(1, 2, 1), (2, 5, 4), (1, 5, 7)]
    g = WeightGraph(SAMPLE_EDGES_LIST)
    start, end = 1, 5
    cost, path = dijkstra(g, start, end)
    print(f"The shortest path from {start} to {end}: {path} with cost {cost}")

    print("\n")
    print("=" * 10)
    SAMPLE_EDGES_LIST = [(1, 2, 1), (2, 5, 4), (1, 5, 7)]
    g = WeightGraph(SAMPLE_EDGES_LIST)
    print(find_mst(g, "kruskal", start=None, required_edges=[(2, 5)]))
