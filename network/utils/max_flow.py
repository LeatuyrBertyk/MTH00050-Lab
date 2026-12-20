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

            for v in network.vertices:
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
