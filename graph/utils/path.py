"""
Find path from one vertex to another.
"""

import heapq
from collections import deque

from graph.graph import Graph
from graph.weight_graph import WeightGraph


def find_path(graph: Graph, start: int, end: int, method="bfs") -> tuple[bool, list]:
    """
    Find path from start to end by either BFS or DFS.
    With BFS, we also get the shortest path between them.
    """
    if (
        start not in graph.vertices
        or end not in graph.vertices
        or method not in ("bfs", "dfs")
    ):
        return (False, [])

    parent: dict = {v: None for v in graph.vertices}
    parent[start] = start

    if method == "bfs":
        queue = deque([start])

        while queue:
            u = queue.popleft()

            for v in graph.adj_list.get(u, []):
                if v == end:
                    parent[end] = u
                    path = [end]
                    cur = v
                    while cur is not None and cur != start:
                        cur = parent[cur]
                        path.append(cur)

                    path.reverse()
                    return (True, path)

                if parent[v] is None:
                    queue.append(v)
                    parent[v] = u
    elif method == "dfs":
        stack = [start]

        while stack:
            u = stack.pop()

            for v in graph.adj_list.get(u, []):
                if v == end:
                    parent[end] = u
                    path = [end]
                    cur = v
                    while cur != start:
                        cur = parent[cur]
                        path.append(cur)

                    path.reverse()
                    return (True, path)

                if parent[v] is None:
                    stack.append(v)
                    parent[v] = u

    return (False, [])


def dijkstra(graph: WeightGraph, start: int, end: int) -> tuple[float | None, list]:
    """
    Find the shortest path from 'start' to 'end' by Dijkstra algorithm.
    """
    if (
        graph.is_empty
        or graph.negative_weight
        or start not in graph.vertices
        or end not in graph.vertices
    ):
        return (None, [])

    if end == start:
        return (0, [start])

    dist = {v: float("inf") for v in graph.vertices}
    parent: dict = {v: None for v in graph.vertices}
    dist[start] = 0
    parent[start] = start

    pq = [(0.0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if u == end:
            break

        if current_dist > dist[u]:
            continue

        for v, w in graph.adj_list.get(u, []):
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))

    if dist[end] == float("inf"):
        return (None, [])

    path = [end]
    cur = end
    while cur is not None and cur != start:
        cur = parent[cur]
        path.append(cur)

    path.reverse()

    return (dist[end], path)
