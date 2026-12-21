"""Minimum Spanning Tree (MST) algorithms: Prim and Kruskal."""

from __future__ import annotations

import heapq
from collections import defaultdict
from typing import Any, Literal

from graph.weight_graph import WeightGraph


def _edge_key(u: Any, v: Any) -> tuple[Any, Any]:
    """Return canonical undirected key for an edge ``(u, v)``."""
    return (u, v) if u <= v else (v, u)


def find_mst(
    graph: WeightGraph,
    method: Literal["kruskal", "prim"] = "kruskal",
    start: Any = None,
    required_edges: list[tuple[Any, Any]] | None = None,
) -> tuple[float | None, list[tuple[Any, Any, float]]]:
    """Find a Minimum Spanning Tree (MST) using Prim's or Kruskal's algorithm.

    Args:
        graph: Weighted undirected graph (edges are treated as undirected).
        method: Algorithm to use, either ``"kruskal"`` or ``"prim"``.
        start: Optional starting vertex for Prim's algorithm. Defaults to the
            first vertex in ``graph.vertices``.
        required_edges: Optional list of ``(u, v)`` edges that must be included
            in the resulting spanning tree.

    Returns:
        Tuple ``(total_cost, mst_edges)`` where ``mst_edges`` is a list of
        ``(u, v, weight)`` tuples, or ``(None, [])`` if no valid spanning tree
        exists.
    """
    if graph.is_empty:
        return (None, [])

    if method == "prim":
        chosen_start = start if start is not None else graph.vertices[0]
        return prim(graph, chosen_start, required_edges=required_edges)
    if method == "kruskal":
        return kruskal(graph, required_edges=required_edges)

    return (None, [])


def prim(
    graph: WeightGraph,
    start: Any,
    required_edges: list[tuple[Any, Any]] | None = None,
) -> tuple[float | None, list[tuple[Any, Any, float]]]:
    """Find a Minimum Spanning Tree using Prim's algorithm.

    Args:
        graph: Weighted graph whose edges are treated as undirected.
        start: Starting vertex for growing the spanning tree.
        required_edges: Optional list of ``(u, v)`` edges forced into the MST.
            Returns ``(None, [])`` if any required edge is missing from the
            graph or if the required edges form a cycle.

    Returns:
        Tuple ``(total_cost, mst_edges)`` or ``(None, [])`` if the graph is
        disconnected or constraints cannot be satisfied.
    """
    if graph.is_empty or start not in graph.vertices:
        return (None, [])

    edge_weights: dict[tuple[Any, Any], float] = {}
    for u, v, w in graph.edges:
        key = _edge_key(u, v)
        if key not in edge_weights or w < edge_weights[key]:
            edge_weights[key] = w

    required_set: set[tuple[Any, Any]] = set()
    if required_edges:
        dsu_parent = {v: v for v in graph.vertices}

        def _find(x: Any) -> Any:
            while dsu_parent[x] != x:
                dsu_parent[x] = dsu_parent[dsu_parent[x]]
                x = dsu_parent[x]
            return x

        for u, v in required_edges:
            key = _edge_key(u, v)
            if key not in edge_weights or key in required_set:
                return (None, [])
            ru, rv = _find(u), _find(v)
            if ru == rv:
                return (None, [])
            dsu_parent[rv] = ru
            required_set.add(key)

    undirected_adj: defaultdict[Any, list[tuple[Any, float]]] = defaultdict(list)
    for (u, v), w in edge_weights.items():
        undirected_adj[u].append((v, w))
        undirected_adj[v].append((u, w))

    visited: set[Any] = set()
    mst: list[tuple[Any, Any, float]] = []
    total_cost = 0.0

    # Priority tuple: (priority_tier, weight, vertex, parent_vertex)
    # priority_tier is 0 for required edges and 1 for regular edges.
    pq: list[tuple[int, float, Any, Any]] = [(0, 0.0, start, None)]

    while pq and len(visited) < graph.num_vertices:
        _, weight, u, par = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)
        if par is not None:
            a, b = _edge_key(par, u)
            mst.append((a, b, weight))
            total_cost += weight

        for v, w in undirected_adj[u]:
            if v not in visited:
                tier = 0 if _edge_key(u, v) in required_set else 1
                heapq.heappush(pq, (tier, w, v, u))

    if len(visited) != graph.num_vertices:
        return (None, [])

    return (total_cost, mst)


def kruskal(
    graph: WeightGraph,
    required_edges: list[tuple[Any, Any]] | None = None,
) -> tuple[float | None, list[tuple[Any, Any, float]]]:
    """Find a Minimum Spanning Tree using Kruskal's algorithm with Disjoint Set Union.

    Args:
        graph: Weighted graph whose edges are treated as undirected.
        required_edges: Optional list of ``(u, v)`` edges forced into the MST.
            Returns ``(None, [])`` if any required edge is missing from the
            graph or if the required edges form a cycle.

    Returns:
        Tuple ``(total_cost, mst_edges)`` or ``(None, [])`` if the graph is
        disconnected or constraints cannot be satisfied.
    """
    if graph.is_empty:
        return (None, [])

    parent = {v: v for v in graph.vertices}
    size = {v: 1 for v in graph.vertices}

    def find(u: Any) -> Any:
        if u != parent[u]:
            parent[u] = find(parent[u])
        return parent[u]

    def unite(u: Any, v: Any) -> bool:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        if size[rv] > size[ru]:
            ru, rv = rv, ru
        size[ru] += size[rv]
        parent[rv] = ru
        return True

    edges = sorted(graph.edges, key=lambda x: (x[2], x[0], x[1]))
    edge_weights: dict[tuple[Any, Any], float] = {}
    for u, v, w in edges:
        key = _edge_key(u, v)
        if key not in edge_weights:
            edge_weights[key] = w

    mst: list[tuple[Any, Any, float]] = []
    total_cost = 0.0
    num_vertices = graph.num_vertices

    if required_edges:
        for u, v in required_edges:
            key = _edge_key(u, v)
            if key not in edge_weights:
                return (None, [])
            if not unite(key[0], key[1]):
                return (None, [])
            w = edge_weights[key]
            mst.append((key[0], key[1], w))
            total_cost += w

    for u, v, w in edges:
        if len(mst) == num_vertices - 1:
            break
        if unite(u, v):
            a, b = _edge_key(u, v)
            mst.append((a, b, w))
            total_cost += w

    if len(mst) == num_vertices - 1:
        return (total_cost, mst)

    return (None, [])
