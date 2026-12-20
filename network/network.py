"""
Network declaration.
"""

from collections import defaultdict


class Network:
    def __init__(self, edge_list=None):
        if not edge_list:
            self.is_empty = True
            return

        self.is_empty = False
        self.edges = edge_list
        self.num_edges = len(self.edges)
        self.adj_list = defaultdict(list)

        seen_vertices = set()
        for u, v, w in self.edges:
            self.adj_list[u].append((v, w))

            seen_vertices.add(u)
            seen_vertices.add(v)

        self.vertices = list(seen_vertices)
        self.num_vertices = len(self.vertices)

        index = {v: idx for idx, v in enumerate(self.vertices)}
        self.adj_matrix = [[0] * self.num_vertices for _ in range(self.num_vertices)]
        for u, v, w in self.edges:
            self.adj_matrix[index[u]][index[v]] = w
