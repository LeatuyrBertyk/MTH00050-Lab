"""Path-finding and shortest-path algorithms for graphs."""

from __future__ import annotations

import heapq
from collections import deque
from typing import Any, Literal

from graph.graph import Graph
from graph.weight_graph import WeightGraph


def _reconstruct_path(parent: dict[Any, Any], start: Any, end: Any) -> list[Any]:
    """Reconstruct path from ``start`` to ``end`` using a parent mapping."""
    path = [end]
    cur = end
    while cur != start:
        cur = parent[cur]
        path.append(cur)
    path.reverse()
    return path


def find_path(
    graph: Graph,
    start: Any,
    end: Any,
    method: Literal["bfs", "dfs"] = "bfs",
) -> tuple[bool, list[Any]]:
    """Find a path between ``start`` and ``end`` using BFS or DFS.

    When ``method="bfs"``, the returned path is guaranteed to have the minimum
    number of edges (shortest path in an unweighted graph).

    Args:
        graph: Target unweighted graph.
        start: Source vertex.
        end: Destination vertex.
        method: Search algorithm, either ``"bfs"`` or ``"dfs"``.

    Returns:
        Tuple ``(found, path)``. Returns ``(False, [])`` if no path exists or
        if inputs are invalid.
    """
    if (
        graph.is_empty
        or start not in graph.adj_list
        or end not in graph.adj_list
        or method not in ("bfs", "dfs")
    ):
        return (False, [])

    if start == end:
        return (True, [start])

    parent: dict[Any, Any] = {v: None for v in graph.vertices}
    parent[start] = start

    if method == "bfs":
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph.adj_list[u]:
                if parent[v] is None:
                    parent[v] = u
                    if v == end:
                        return (True, _reconstruct_path(parent, start, end))
                    queue.append(v)
    else:
        stack = [start]
        while stack:
            u = stack.pop()
            for v in graph.adj_list[u]:
                if parent[v] is None:
                    parent[v] = u
                    if v == end:
                        return (True, _reconstruct_path(parent, start, end))
                    stack.append(v)

    return (False, [])


def dijkstra(
    graph: WeightGraph, start: Any, end: Any
) -> tuple[float | None, list[Any]]:
    """Find the shortest path from ``start`` to ``end`` using Dijkstra's algorithm.

    Requires all edge weights to be non-negative.

    Args:
        graph: Weighted graph with non-negative edge weights.
        start: Source vertex.
        end: Destination vertex.

    Returns:
        Tuple ``(total_cost, path)`` where ``total_cost`` is the minimum path
        weight and ``path`` is the ordered list of vertices. Returns
        ``(None, [])`` if the graph is empty, has negative weights, or ``end``
        is unreachable from ``start``.
    """
    if (
        graph.is_empty
        or graph.negative_weight
        or start not in graph.vertices
        or end not in graph.vertices
    ):
        return (None, [])

    if end == start:
        return (0.0, [start])

    dist: dict[Any, float] = {v: float("inf") for v in graph.vertices}
    parent: dict[Any, Any] = {v: None for v in graph.vertices}
    dist[start] = 0.0
    parent[start] = start

    pq: list[tuple[float, Any]] = [(0.0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if u == end:
            break
        if current_dist > dist[u]:
            continue

        for v, w in graph.adj_list.get(u, []):
            new_dist = dist[u] + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(pq, (new_dist, v))

    if dist[end] == float("inf"):
        return (None, [])

    return (float(dist[end]), _reconstruct_path(parent, start, end))
