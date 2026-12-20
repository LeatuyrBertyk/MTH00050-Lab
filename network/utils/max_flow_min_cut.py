"""
Max-flow Min-cur problem solving by Ford-Fulkerson and Edmons-Karp algorithm.
"""

from collections import deque

from network.network import Network


def max_flow(network: Network, s: int, t: int, method="ford-fulkerson") -> float:
    """
    Find max-flow by  eitheer Ford-Fulkerson or Edmonds-Karp.
    """
    if (
        network.is_empty
        or s not in network.vertices
        or t not in network.vertices
        or s == t
        or method not in ("ford-fulkerson", "edmonds-karp")
    ):
        return 0.0

    residual = [row[:] for row in network.adj_matrix]
    res = 0.0

    def find_augmenting_path(use_bfs: bool) -> tuple[float | None, dict]:
        """
        Find augmenting path by:
            - BFS when Edmons-Karp
            - DFS when Ford-Fulkerson
        """
        parent: dict[int, int | None] = {v: None for v in network.vertices}
        parent[s] = s
        container = deque([s])

        while container:
            u = container.popleft() if use_bfs else container.pop()

            for v, _ in network.adj_list.get(u, []):
                if parent[v] is None and residual[u][v] > 0:
                    parent[v] = u

                    if v == t:
                        path_flow = float("inf")
                        cur = t
                        while cur != s:
                            prev = parent[cur]
                            assert prev is not None
                            path_flow = min(path_flow, residual[prev][cur])
                            cur = prev
                        return (path_flow, parent)

                    container.append(v)

        return (None, parent)

    use_bfs = method == "edmonds-karp"

    while True:
        path_flow, parent = find_augmenting_path(use_bfs)
        if path_flow is None:
            break

        res += path_flow

        cur = t
        while cur != s:
            u = parent[cur]
            assert u is not None
            residual[u][cur] -= path_flow
            residual[cur][u] += path_flow
            cur = u

    return res


def min_cut(network: Network, s: int, t: int) -> list:
    if network.is_empty or s not in network.vertices or t not in network.vertices:
        return []

    residual = [row[:] for row in network.adj_matrix]

    def find_augmenting_path() -> tuple[float | None, dict]:
        parent: dict[int, int | None] = {v: None for v in network.vertices}
        parent[s] = s
        queue = deque([s])

        while queue:
            u = queue.popleft()
            for v, _ in network.adj_list.get(u, []):
                if parent[v] is None and residual[u][v] > 0:
                    parent[v] = u

                    if v == t:
                        path_flow = float("inf")
                        cur = t
                        while cur is not None and cur != s:
                            prev = parent[cur]
                            assert prev is not None
                            path_flow = min(path_flow, residual[prev][cur])
                            cur = prev
                        return (path_flow, parent)

                    queue.append(v)
        return (None, parent)

    while True:
        path_flow, parent = find_augmenting_path()
        if path_flow is None:
            break

        cur = t

        while cur != s:
            prev = parent[cur]
            assert prev is not None
            residual[prev][cur] -= path_flow
            residual[cur][prev] += path_flow
            cur = prev

    visited = {v: False for v in network.vertices}
    queue = deque([s])
    visited[s] = True
    while queue:
        u = queue.popleft()
        for v, _ in network.adj_list.get(u, []):
            if not visited[v] and residual[u][v] > 0:
                visited[v] = True
                queue.append(v)

    res = []
    for u, v, w in network.edges:
        if visited[u] and not visited[v]:
            res.append((u, v, w))

    return res
