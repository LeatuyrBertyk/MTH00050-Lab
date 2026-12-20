"""
Find Minimum Spanning Tree (MST) by Prim and Kruskal algorithm.
"""

import heapq

from graph.weight_graph import WeightGraph


def find_mst(
    graph: WeightGraph, method="kruskal", start=None, required_edges=None
) -> tuple[float | None, list]:
    """
    Find MST by either Prim or Kruskal algorithm.
    """
    if graph.is_empty:
        return (None, [])

    if method == "prim":
        start = start if start is not None else graph.vertices[0]
        return prim(graph, start, required_edges=required_edges)
    elif method == "kruskal":
        return kruskal(graph, required_edges=required_edges)

    return (None, [])


def prim(
    graph: WeightGraph, start: int, required_edges: list[tuple[int, int]] | None = None
) -> tuple[float | None, list]:
    """
    Find MST by Prim algorithm
    """
    if graph.is_empty or start not in graph.vertices:
        return (None, [])

    visited = set()
    parent: dict[int, int | None] = {v: None for v in graph.vertices}
    d = {v: float("inf") for v in graph.vertices}
    mst = []
    total_cost = 0.0

    pq = [(0.0, start)]

    while pq:
        current_weight, u = heapq.heappop(pq)

        if u in visited:
            continue

        total_cost += current_weight
        visited.add(u)

        if u != start:
            mst.append((u, parent[u], current_weight))

        for v, w in graph.adj_list.get(u, []):
            if v not in visited and w < d[v]:
                heapq.heappush(pq, (w, v))
                d[v] = w
                parent[v] = u

    if len(visited) != graph.num_vertices:
        return (None, [])

    mst = [(min(u, v), max(u, v), w) for u, v, w in mst]

    return (total_cost, mst)


def kruskal(
    graph: WeightGraph, required_edges: list[tuple[int, int]] | None = None
) -> tuple[float | None, list]:
    """
    Find MST by Kruskal algorithm
    """
    if graph.is_empty:
        return (None, [])

    parent = {v: v for v in graph.vertices}
    size = {v: 1 for v in graph.vertices}

    def find(u: int) -> int:
        if u == parent[u]:
            return u

        return parent[u]

    def unite(u: int, v: int) -> bool:
        u = find(u)
        v = find(v)

        if u == v:
            return False

        if size[v] > size[u]:
            u, v = v, u

        size[u] += size[v]
        parent[v] = u

        return True

    edges = sorted(graph.edges, key=lambda x: (x[2], x[0], x[1]))
    edge_weights = {(min(u, v), max(u, v)): w for u, v, w in edges}
    mst = []
    total_cost = 0
    num_vertices = graph.num_vertices

    if required_edges:
        required_edges = [(min(u, v), max(u, v)) for u, v in required_edges]
        for u, v in required_edges:
            if (u, v) not in edge_weights:
                return (None, [])
            if not unite(u, v):
                return (None, [])

            mst.append((u, v, edge_weights[(u, v)]))
            total_cost += edge_weights[(u, v)]

    for u, v, w in edges:
        if len(mst) == num_vertices - 1:
            break

        if unite(u, v):
            mst.append((u, v, w))
            total_cost += w

    if len(mst) == num_vertices - 1:
        return (total_cost, mst)

    return (None, [])
