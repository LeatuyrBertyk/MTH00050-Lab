"""Max-Flow and Min-Cut algorithms: Ford-Fulkerson and Edmonds-Karp."""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Any, Literal

from network.network import Network


def _build_residual(network: Network) -> defaultdict[Any, dict[Any, float]]:
    """Build residual capacity graph including reverse edges initialized to 0."""
    residual: defaultdict[Any, dict[Any, float]] = defaultdict(dict)
    for u, v, w in network.edges:
        residual[u][v] = residual[u].get(v, 0.0) + float(w)
        residual[v].setdefault(u, 0.0)
    return residual


def _find_augmenting_path(
    residual: defaultdict[Any, dict[Any, float]],
    vertices: list[Any],
    s: Any,
    t: Any,
    use_bfs: bool,
) -> tuple[float | None, dict[Any, Any]]:
    """Search for an augmenting s-t path in the residual network.

    Uses BFS when ``use_bfs=True`` (Edmonds-Karp) and DFS otherwise
    (Ford-Fulkerson).
    """
    parent: dict[Any, Any] = {v: None for v in vertices}
    parent[s] = s
    container: deque[Any] = deque([s])

    while container:
        u = container.popleft() if use_bfs else container.pop()

        for v, cap in residual[u].items():
            if parent[v] is None and cap > 0:
                parent[v] = u
                if v == t:
                    path_flow = float("inf")
                    cur = t
                    while cur != s:
                        prev = parent[cur]
                        path_flow = min(path_flow, residual[prev][cur])
                        cur = prev
                    return (path_flow, parent)
                container.append(v)

    return (None, parent)


def max_flow(
    network: Network,
    s: Any,
    t: Any,
    method: Literal["ford-fulkerson", "edmonds-karp"] = "ford-fulkerson",
) -> float:
    """Compute the maximum s-t flow using Ford-Fulkerson or Edmonds-Karp.

    Args:
        network: Directed flow network with non-negative edge capacities.
        s: Source vertex.
        t: Sink vertex.
        method: Augmenting-path strategy — ``"ford-fulkerson"`` (DFS) or
            ``"edmonds-karp"`` (BFS).

    Returns:
        Maximum flow value from ``s`` to ``t``, or ``0.0`` if inputs are invalid
        or ``t`` is unreachable from ``s``.
    """
    if (
        network.is_empty
        or s not in network.vertex_index
        or t not in network.vertex_index
        or s == t
        or method not in ("ford-fulkerson", "edmonds-karp")
    ):
        return 0.0

    residual = _build_residual(network)
    use_bfs = method == "edmonds-karp"
    total_flow = 0.0

    while True:
        path_flow, parent = _find_augmenting_path(
            residual, network.vertices, s, t, use_bfs=use_bfs
        )
        if path_flow is None:
            break

        total_flow += path_flow
        cur = t
        while cur != s:
            prev = parent[cur]
            residual[prev][cur] -= path_flow
            residual[cur][prev] += path_flow
            cur = prev

    return total_flow


def min_cut(
    network: Network, s: Any, t: Any
) -> list[tuple[Any, Any, float]]:
    """Find a minimum s-t cut using the Max-Flow Min-Cut Theorem (Edmonds-Karp).

    Computes the residual graph after maximizing flow from ``s`` to ``t``, then
    returns all original edges crossing from the ``s``-reachable partition to
    the unreachable partition.

    Args:
        network: Directed flow network with non-negative edge capacities.
        s: Source vertex.
        t: Sink vertex.

    Returns:
        List of ``(u, v, capacity)`` edges forming a minimum s-t cut, or ``[]``
        if inputs are invalid.
    """
    if (
        network.is_empty
        or s not in network.vertex_index
        or t not in network.vertex_index
        or s == t
    ):
        return []

    residual = _build_residual(network)

    while True:
        path_flow, parent = _find_augmenting_path(
            residual, network.vertices, s, t, use_bfs=True
        )
        if path_flow is None:
            break

        cur = t
        while cur != s:
            prev = parent[cur]
            residual[prev][cur] -= path_flow
            residual[cur][prev] += path_flow
            cur = prev

    visited: dict[Any, bool] = {v: False for v in network.vertices}
    visited[s] = True
    queue: deque[Any] = deque([s])

    while queue:
        u = queue.popleft()
        for v, cap in residual[u].items():
            if not visited[v] and cap > 0:
                visited[v] = True
                queue.append(v)

    return [
        (u, v, w) for u, v, w in network.edges if visited[u] and not visited[v]
    ]
