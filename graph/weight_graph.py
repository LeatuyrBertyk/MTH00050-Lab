"""Weighted graph data structure."""

from __future__ import annotations

from collections import defaultdict
from typing import Any


class WeightGraph:
    """Representation of a weighted graph built from an edge list.

    Attributes:
        is_empty: Whether the graph contains no edges.
        is_directed: Whether edges are stored as directed in ``adj_list``.
        edges: List of ``(u, v, weight)`` tuples.
        num_edges: Total number of edges in ``edges``.
        negative_weight: ``True`` if any edge has a strictly negative weight.
        adj_list: Adjacency list mapping ``u`` to ``[(v, weight), ...]``.
        vertices: Ordered list of unique vertices appearing in ``edges``.
        num_vertices: Total number of unique vertices ``|V|``.
    """

    def __init__(
        self,
        edge_list: list[tuple[Any, Any, float]] | None = None,
        directed: bool = True,
    ) -> None:
        """Initialize a WeightGraph from a list of weighted edges.

        Args:
            edge_list: Sequence of ``(u, v, weight)`` tuples. If ``None`` or
                empty, creates an empty graph.
            directed: If ``True`` (default), adds ``(v, w)`` only to ``adj_list[u]``.
                If ``False``, adds both directions to ``adj_list``.
        """
        self.is_directed: bool = directed

        if not edge_list:
            self.is_empty: bool = True
            self.edges: list[tuple[Any, Any, float]] = []
            self.num_edges: int = 0
            self.negative_weight: bool = False
            self.adj_list: defaultdict[Any, list[tuple[Any, float]]] = defaultdict(list)
            self.vertices: list[Any] = []
            self.num_vertices: int = 0
            return

        self.is_empty = False
        self.edges = list(edge_list)
        self.num_edges = len(self.edges)
        self.negative_weight = False
        self.adj_list = defaultdict(list)

        seen_vertices: set[Any] = set()
        self.vertices = []
        for u, v, w in self.edges:
            self.adj_list[u].append((v, w))
            if not directed:
                self.adj_list[v].append((u, w))

            for vertex in (u, v):
                if vertex not in seen_vertices:
                    seen_vertices.add(vertex)
                    self.vertices.append(vertex)

            if w < 0:
                self.negative_weight = True

        self.num_vertices = len(self.vertices)
