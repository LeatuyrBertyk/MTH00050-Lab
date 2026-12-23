"""Unweighted graph data structure and structural analysis methods."""

from __future__ import annotations

from collections import deque
from typing import Any, Literal


class Graph:
    """Representation of an unweighted graph (directed or undirected).

    Attributes:
        is_empty: Whether the graph contains no vertices.
        adj_list: Adjacency list mapping each vertex to its neighbor list.
        vertices: Ordered list of vertices in the graph.
        num_vertices: Total number of vertices ``|V|``.
        adj_matrix: ``|V| x |V|`` binary adjacency matrix.
        is_directed: ``True`` if the adjacency matrix is asymmetric.
        edges: List of unique edges (``(u, v)`` if directed, ``frozenset({u, v})``
            if undirected).
        num_edges: Total number of unique edges ``|E|``.
        leaves: Vertices with adjacency list length equal to 1.
        isolated: Vertices with adjacency list length equal to 0.
    """

    def __init__(self, adj_list: dict[Any, list[Any]] | None = None) -> None:
        """Initialize a Graph from an adjacency list.

        Args:
            adj_list: Mapping from each vertex to a list of adjacent vertices.
                If ``None`` or empty, creates an empty graph.
        """
        if not adj_list:
            self.is_empty: bool = True
            self.adj_list: dict[Any, list[Any]] = {}
            self.vertices: list[Any] = []
            self.num_vertices: int = 0
            self.adj_matrix: list[list[int]] = []
            self.is_directed: bool = False
            self.edges: list[tuple[Any, Any] | frozenset[Any]] = []
            self.num_edges: int = 0
            self.leaves: list[Any] = []
            self.isolated: list[Any] = []
            return

        self.is_empty = False
        self.adj_list = {u: list(neighbors) for u, neighbors in adj_list.items()}
        for neighbors in list(self.adj_list.values()):
            for v in neighbors:
                if v not in self.adj_list:
                    self.adj_list[v] = []

        self.vertices = list(self.adj_list)
        self.num_vertices = len(self.vertices)

        index = {vertex: idx for idx, vertex in enumerate(self.vertices)}
        self.adj_matrix = [[0] * self.num_vertices for _ in range(self.num_vertices)]
        for u in self.vertices:
            for v in self.adj_list[u]:
                self.adj_matrix[index[u]][index[v]] = 1

        self.is_directed = any(
            self.adj_matrix[i][j] != self.adj_matrix[j][i]
            for i in range(self.num_vertices)
            for j in range(i + 1, self.num_vertices)
        )

        self.edges = []
        seen_edges: set[tuple[Any, Any] | frozenset[Any]] = set()
        for u in self.vertices:
            for v in self.adj_list[u]:
                edge: tuple[Any, Any] | frozenset[Any] = (
                    (u, v) if self.is_directed else frozenset((u, v))
                )
                if edge not in seen_edges:
                    self.edges.append(edge)
                    seen_edges.add(edge)

        self.num_edges = len(self.edges)
        self.leaves = [u for u in self.vertices if len(self.adj_list[u]) == 1]
        self.isolated = [u for u in self.vertices if len(self.adj_list[u]) == 0]

    def degree(self, u: Any) -> int:
        """Return the degree of vertex ``u`` (out-degree if directed).

        Args:
            u: Target vertex.

        Returns:
            Degree of ``u``, or ``0`` if the graph is empty or ``u`` is absent.
        """
        if self.is_empty or u not in self.adj_list:
            return 0
        return len(self.adj_list[u])

    def in_degree(self, u: Any) -> int:
        """Return the in-degree of vertex ``u`` in a directed graph.

        Args:
            u: Target vertex.

        Returns:
            Number of incoming edges to ``u``, or ``0`` if the graph is empty,
            undirected, or does not contain ``u``.
        """
        if self.is_empty or u not in self.adj_list or not self.is_directed:
            return 0
        return sum(1 for v in self.vertices if u in self.adj_list[v])

    def out_degree(self, u: Any) -> int:
        """Return the out-degree of vertex ``u`` in a directed graph.

        Args:
            u: Target vertex.

        Returns:
            Number of outgoing edges from ``u``, or ``0`` if the graph is empty,
            undirected, or does not contain ``u``.
        """
        if self.is_empty or u not in self.adj_list or not self.is_directed:
            return 0
        return len(self.adj_list[u])

    @property
    def is_complete(self) -> bool:
        """Return ``True`` if every pair of distinct vertices is adjacent (``K_n``)."""
        if self.is_empty:
            return False

        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if i != j and self.adj_matrix[i][j] != 1:
                    return False
        return True

    @property
    def is_circular(self) -> bool:
        """Return ``True`` if the graph forms a single cycle (``C_n``)."""
        if self.is_empty:
            return False

        if self.is_directed:
            if not all(len(self.adj_list[u]) == 1 for u in self.vertices):
                return False
        else:
            if self.num_vertices < 3 or not all(
                len(self.adj_list[u]) == 2 for u in self.vertices
            ):
                return False

        start = self.vertices[0]
        cur = start
        prev = None

        for count in range(self.num_vertices):
            nxt = next(
                (
                    u
                    for u in self.adj_list[cur]
                    if (self.is_directed or u != prev)
                ),
                None,
            )
            if nxt is None:
                return False

            prev = cur
            cur = nxt

            if count < self.num_vertices - 1 and cur == start:
                return False

        return cur == start

    @property
    def is_star(self) -> bool:
        """Return ``True`` if the undirected graph is a star graph (``S_n``)."""
        if self.is_empty or self.is_directed or self.num_vertices <= 1:
            return False

        if self.num_vertices == 2 and self.num_edges == 1:
            return True

        centers = [
            u for u in self.vertices if len(self.adj_list[u]) == self.num_vertices - 1
        ]
        leaves = [u for u in self.vertices if len(self.adj_list[u]) == 1]

        return len(centers) == 1 and len(leaves) == self.num_vertices - 1

    @property
    def is_wheel(self) -> bool:
        """Return ``True`` if the undirected graph is a wheel graph (``W_n``)."""
        if self.is_empty or self.is_directed or self.num_vertices < 4:
            return False

        hubs = [
            u for u in self.vertices if len(self.adj_list[u]) == self.num_vertices - 1
        ]
        rims = [u for u in self.vertices if len(self.adj_list[u]) == 3]

        if self.num_vertices == 4:
            if len(hubs) != 4:
                return False
            hub = self.vertices[0]
            start = self.vertices[1]
            rim_len = 3
        else:
            if len(hubs) != 1 or len(rims) != self.num_vertices - 1:
                return False
            hub = hubs[0]
            start = rims[0]
            rim_len = len(rims)

        cur = start
        prev = None

        for count in range(rim_len):
            nxt = next(
                (u for u in self.adj_list[cur] if u != prev and u != hub),
                None,
            )
            if nxt is None:
                return False

            prev = cur
            cur = nxt

            if count < rim_len - 1 and cur == start:
                return False

        return cur == start

    @property
    def is_connected(self) -> bool:
        """Return ``True`` if all vertices are reachable from the first vertex."""
        if self.is_empty:
            return False

        start = self.vertices[0]
        visited = {start}
        queue = deque([start])

        while queue:
            u = queue.popleft()
            for v in self.adj_list[u]:
                if v not in visited:
                    visited.add(v)
                    queue.append(v)

        return len(visited) == self.num_vertices

    def _bipartite_coloring(self) -> dict[Any, int] | None:
        """Attempt 2-coloring via BFS; return color map or ``None`` if not bipartite."""
        color = {v: -1 for v in self.vertices}

        for u in self.vertices:
            if color[u] != -1:
                continue

            color[u] = 0
            queue = deque([u])

            while queue:
                cur = queue.popleft()
                for v in self.adj_list[cur]:
                    if color[v] != -1:
                        if color[v] == color[cur]:
                            return None
                    else:
                        color[v] = 1 - color[cur]
                        queue.append(v)

        return color

    @property
    def is_bipartite(self) -> bool:
        """Return ``True`` if the graph is 2-colorable (bipartite)."""
        if self.is_empty:
            return False
        return self._bipartite_coloring() is not None

    @property
    def is_complete_bipartite(self) -> bool:
        """Return ``True`` if the undirected graph is complete bipartite ``K_{m,n}``."""
        if self.is_empty or self.is_directed:
            return False

        color = self._bipartite_coloring()
        if color is None:
            return False

        left = [u for u in self.vertices if color[u] == 0]
        right = [u for u in self.vertices if color[u] == 1]

        if not left or not right:
            return False

        return all(v in self.adj_list[u] for u in left for v in right)

    @property
    def num_connected_components(self) -> int:
        """Return the number of connected components in the graph."""
        if self.is_empty:
            return 0

        components = 0
        visited = {v: False for v in self.vertices}

        for u in self.vertices:
            if visited[u]:
                continue

            components += 1
            visited[u] = True
            queue = deque([u])

            while queue:
                cur = queue.popleft()
                for v in self.adj_list[cur]:
                    if not visited[v]:
                        visited[v] = True
                        queue.append(v)

        return components

    def traverse(
        self, start: Any, method: Literal["bfs", "dfs"] = "bfs"
    ) -> list[Any]:
        """Traverse the graph starting from ``start`` using BFS or DFS.

        Args:
            start: Starting vertex.
            method: Traversal strategy, either ``"bfs"`` or ``"dfs"``.

        Returns:
            Ordered list of visited vertices, or ``[]`` if inputs are invalid.
        """
        if self.is_empty or start not in self.adj_list or method not in ("dfs", "bfs"):
            return []

        res: list[Any] = []
        visited = {start}

        if method == "bfs":
            queue = deque([start])
            while queue:
                cur = queue.popleft()
                res.append(cur)
                for v in self.adj_list[cur]:
                    if v not in visited:
                        visited.add(v)
                        queue.append(v)
        else:
            stack = [start]
            while stack:
                cur = stack.pop()
                res.append(cur)
                for v in self.adj_list[cur]:
                    if v not in visited:
                        visited.add(v)
                        stack.append(v)

        return res

    @staticmethod
    def _dfs_count(remain: dict[Any, list[Any]], start: Any) -> int:
        """Count vertices reachable from ``start`` in ``remain`` using DFS."""
        visited = {start}
        stack = [start]

        while stack:
            cur = stack.pop()
            for nxt in remain[cur]:
                if nxt not in visited:
                    visited.add(nxt)
                    stack.append(nxt)

        return len(visited)

    def _is_valid_next_edge(
        self, remain: dict[Any, list[Any]], u: Any, v: Any
    ) -> bool:
        """Return ``True`` if ``(u, v)`` is a valid next edge for Fleury."""
        if len(remain[u]) == 1:
            return True

        count_before = self._dfs_count(remain, u)

        remain[u].remove(v)
        if not self.is_directed and u != v:
            remain[v].remove(u)

        count_after = self._dfs_count(remain, v)

        remain[u].append(v)
        if not self.is_directed and u != v:
            remain[v].append(u)

        return count_before <= count_after

    def _hierholzer(self, start: Any, remain: dict[Any, list[Any]]) -> list[Any]:
        """Construct an Eulerian trail from ``start`` using Hierholzer's algorithm."""
        res: list[Any] = []
        stack = [start]

        while stack:
            cur = stack[-1]
            if remain[cur]:
                nxt = remain[cur].pop()
                if not self.is_directed and cur != nxt:
                    remain[nxt].remove(cur)
                stack.append(nxt)
            else:
                res.append(stack.pop())

        res.reverse()
        return res

    def _fleury(self, start: Any, remain: dict[Any, list[Any]]) -> list[Any]:
        """Construct an Eulerian trail from ``start`` using Fleury's algorithm."""
        trail: list[Any] = [start]
        cur = start

        while remain[cur]:
            for nxt in list(remain[cur]):
                if self._is_valid_next_edge(remain, cur, nxt):
                    remain[cur].remove(nxt)
                    if not self.is_directed and cur != nxt:
                        remain[nxt].remove(cur)
                    trail.append(nxt)
                    cur = nxt
                    break
            else:
                break

        return trail

    def euler_path_circuit(
        self, method: Literal["hierholzer", "fleury"] = "hierholzer"
    ) -> tuple[Literal["path", "circuit"] | None, list[Any]]:
        """Find an Eulerian path or circuit using Hierholzer's or Fleury's algorithm.

        Args:
            method: Algorithm name, either ``"hierholzer"`` or ``"fleury"``.

        Returns:
            Tuple ``(kind, trail)`` where ``kind`` is ``"path"``, ``"circuit"``,
            or ``None`` if no Eulerian trail exists, and ``trail`` is the vertex
            sequence (or ``[]``).
        """
        if self.is_empty or method not in ("hierholzer", "fleury"):
            return (None, [])

        euler_type: Literal["path", "circuit"]
        if self.is_directed:
            if not all(
                abs(self.in_degree(u) - self.out_degree(u)) <= 1
                for u in self.vertices
            ):
                return (None, [])
            starts = [
                u for u in self.vertices if self.out_degree(u) == self.in_degree(u) + 1
            ]
            ends = [
                u for u in self.vertices if self.in_degree(u) == self.out_degree(u) + 1
            ]
            if len(starts) == 1 and len(ends) == 1:
                euler_type = "path"
                start = starts[0]
            elif not starts and not ends:
                euler_type = "circuit"
                start = next((u for u in self.vertices if self.out_degree(u) > 0), None)
            else:
                return (None, [])
        else:
            odd_vertices = [u for u in self.vertices if self.degree(u) % 2 == 1]
            if len(odd_vertices) == 2:
                euler_type = "path"
                start = odd_vertices[0]
            elif not odd_vertices:
                euler_type = "circuit"
                start = next((u for u in self.vertices if self.degree(u) > 0), None)
            else:
                return (None, [])

        if start is None:
            return (None, [])

        remain = {v: list(self.adj_list[v]) for v in self.vertices}
        res = (
            self._hierholzer(start, remain)
            if method == "hierholzer"
            else self._fleury(start, remain)
        )

        if len(res) == self.num_edges + 1:
            return (euler_type, res)
        return (None, [])
