"""
Find path from one vertex to another by either 'bfs' or 'dfs`.
With 'bfs', we also get the shortest path between them.
"""

from collections import deque

from graph import Graph


def find_path(graph: Graph, start: int, end: int, method="bfs") -> tuple[bool, list]:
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
