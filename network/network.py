"""Directed capacitated flow network data structure."""

from __future__ import annotations

from collections import defaultdict
from typing import Any


class Network:
    """Representation of a directed flow network with non-negative capacities.

    Attributes:
        is_empty: Whether the network contains no edges.
        edges: List of ``(u, v, capacity)`` directed edges.
        num_edges: Total number of edges in ``edges``.
        adj_list: Adjacency list mapping ``u`` to ``[(v, capacity), ...]``.
        vertices: Ordered list of unique vertices in the network.
        num_vertices: Total number of unique vertices ``|V|``.
        vertex_index: Mapping from each vertex to its index in ``adj_matrix``.
        adj_matrix: ``|V| x |V|`` capacity matrix (parallel edges summed).
    """

    def __init__(
        self, edge_list: list[tuple[Any, Any, float]] | None = None
    ) -> None:
        """Initialize a Flow Network from a list of directed capacitated edges.

        Args:
            edge_list: Sequence of ``(u, v, capacity)`` tuples with
                ``capacity >= 0``. If ``None`` or empty, creates an empty network.

        Raises:
            ValueError: If any edge has a negative capacity.
        """
        if not edge_list:
            self.is_empty: bool = True
            self.edges: list[tuple[Any, Any, float]] = []
            self.num_edges: int = 0
            self.adj_list: defaultdict[Any, list[tuple[Any, float]]] = defaultdict(list)
            self.vertices: list[Any] = []
            self.num_vertices: int = 0
            self.vertex_index: dict[Any, int] = {}
            self.adj_matrix: list[list[float]] = []
            return

        for _, _, w in edge_list:
            if w < 0:
                raise ValueError("Edge capacity must be non-negative")

        self.is_empty = False
        self.edges = list(edge_list)
        self.num_edges = len(self.edges)
        self.adj_list = defaultdict(list)

        seen_vertices: set[Any] = set()
        self.vertices = []
        for u, v, w in self.edges:
            self.adj_list[u].append((v, w))
            for vertex in (u, v):
                if vertex not in seen_vertices:
                    seen_vertices.add(vertex)
                    self.vertices.append(vertex)

        self.num_vertices = len(self.vertices)
        self.vertex_index = {v: idx for idx, v in enumerate(self.vertices)}
        self.adj_matrix = [[0.0] * self.num_vertices for _ in range(self.num_vertices)]
        for u, v, w in self.edges:
            self.adj_matrix[self.vertex_index[u]][self.vertex_index[v]] += w
