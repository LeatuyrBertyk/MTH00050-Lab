"""
Weighted Graph declaration and methods implementation
"""

from collections import defaultdict


class WeightGraph:
    def __init__(self, edge_list=None):
        if not edge_list:
            self.is_empty = True
            return

        self.is_empty = False
        self.edges = list(edge_list)
        self.num_edges = len(self.edges)
        self.negative_weight = False
        self.adj_list = defaultdict(list)

        seen_edges = set()
        for u, v, w in self.edges:
            self.adj_list[u].append((v, w))
            seen_edges.add(u)
            seen_edges.add(v)

            if w < 0 and self.negative_weight == False:
                self.negative_weight = True

        self.vertices = list(seen_edges)
        self.num_vertices = len(self.vertices)
