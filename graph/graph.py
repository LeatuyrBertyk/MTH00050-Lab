"""
Graph declaration and methods implementation
"""

from collections import deque


class Graph:
    def __init__(self, adj_list=None):
        """
        Attributes:
            - is_empty:     Check if the graph is empty
            - adj_list:     Adjacent list
            - vertices:     Vertice set
            - num_vertices: Quantity of vertice set
            - adj_matrix:   Adjacent matrix
            - is_directed:  Check if the graph is directed or not
            - edges:        List of edges
            - num_edges:    Number of edges
            - leaves:       Leave set
            - isolated:     Isolated vertice set
        """
        if not adj_list:
            self.is_empty = True
            return

        self.is_empty = False
        self.adj_list = adj_list
        self.vertices = list(adj_list)
        self.num_vertices = len(self.vertices)

        index = {vertices: idx for idx, vertices in enumerate(self.vertices)}
        self.adj_matrix = [[0] * self.num_vertices for _ in range(self.num_vertices)]
        for u in self.vertices:
            for v in self.adj_list[u]:
                self.adj_matrix[index[u]][index[v]] = 1

        self.is_directed = False
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if self.adj_matrix[i][j] != self.adj_matrix[j][i]:
                    self.is_directed = True
                    break

        self.edges = []
        seen_edges = set()
        for u in self.vertices:
            for v in self.adj_list.get(u, []):
                edge = (u, v) if self.is_directed else frozenset((u, v))

                if edge not in seen_edges:
                    self.edges.append(edge)
                    seen_edges.add(edge)
        self.num_edges = len(self.edges)
        self.leaves = [u for u in self.vertices if len(self.adj_list[u]) == 1]
        self.isolated = [u for u in self.vertices if len(self.adj_list[u]) == 0]

    def degree(self, u: int) -> int:
        """
        The degree of vertice
        """
        if self.is_empty or u not in self.vertices:
            return 0

        return len(self.adj_list[u])

    def in_degree(self, u: int) -> int:
        """
        The in-degree of vertice in case of the graph is directed
        """
        if self.is_empty or u not in self.vertices or not self.is_directed:
            return 0

        res = 0
        for v in self.vertices:
            if u in self.adj_list[v]:
                res += 1

        return res

    def out_degree(self, u: int) -> int:
        """
        The out-degree of vertice in case of the graph is directed
        """
        if self.is_empty or u not in self.vertices or not self.is_directed:
            return 0

        return len(self.adj_list[u])

    @property
    def is_completed(self) -> bool:
        """
        Check if the graph is completed
        """
        if self.is_empty:
            return False

        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if i != j and self.adj_matrix[i][j] != 1:
                    return False

        return True

    @property
    def is_circular(self) -> bool:
        """
        Check if the graph is circular
        """
        if self.is_empty:
            return False

        if self.is_directed:
            if not all(len(self.adj_list[u]) == 1 for u in self.vertices):
                return False
        else:
            if not all(len(self.adj_list[u]) == 2 for u in self.vertices):
                return False

        start = self.vertices[0]
        cur = start
        prev = None

        num_vertices = self.num_vertices

        for count in range(num_vertices):
            nxt = next((u for u in self.adj_list[cur] if u != prev), None)

            if nxt is None:
                return False

            prev = cur
            cur = nxt

            if count < num_vertices - 1 and cur == start:
                return False

        return cur == start

    @property
    def is_start(self) -> bool:
        """
        Check if the graph is star
        """
        if self.is_empty or self.is_directed or self.num_vertices <= 1:
            return False

        if self.num_vertices == 2 and self.num_edges == 1:
            return True

        center = [
            u for u in self.vertices if len(self.adj_list[u]) == self.num_vertices - 1
        ]

        leaves = [u for u in self.vertices if len(self.adj_list[u]) == 1]

        return len(center) == 1 and len(leaves) == self.num_vertices - 1

    @property
    def is_wheel(self) -> bool:
        """
        Check is the graph is a wheel
        """
        if self.is_empty or self.is_directed or self.num_vertices < 3:
            return False

        hubs = [
            u for u in self.vertices if len(self.adj_list[u]) == self.num_vertices - 1
        ]
        rims = [u for u in self.vertices if len(self.adj_list[u]) == 3]

        # Note: need to handle the case self.num_vertices == 4

        if self.num_vertices == 4:
            if len(hubs) != 4:
                return False

            hub = self.vertices[0]
            start = self.vertices[1]
        else:
            if len(hubs) != 1 or len(rims) != self.num_vertices - 1:
                return False
            hub = hubs[0]
            start = rims[0]

        cur = start
        prev = None
        rims_len = len(rims)

        for count in range(rims_len):
            nxt = next((u for u in self.adj_list[cur] if u != prev and u != hub), None)

            prev = cur
            cur = nxt

            if count < rims_len - 1 and cur == start:
                return False

        return cur == start

    @property
    def is_connected(self) -> bool:
        """
        Check is the graph is connected
        """
        if self.is_empty:
            return False

        visited = set()
        queue = deque([self.vertices[0]])

        while queue:
            u = queue.popleft()
            visited.add(u)

            for v in self.adj_list.get(u, []):
                if v not in visited:
                    queue.append(v)

        return len(visited) == self.num_vertices

    @property
    def is_bipartite(self) -> bool:
        """
        Check is the graph is bipartite
        """
        if self.is_empty:
            return False

        color = {v: -1 for v in self.vertices}

        for u in self.vertices:
            if color[u] != -1:
                continue

            color[u] = 0
            queue = deque([u])

            while queue:
                cur = queue.popleft()
                for v in self.adj_list.get(cur, []):
                    if color[v] != -1:
                        if color[v] == color[cur]:
                            return False
                    else:
                        color[v] = 1 - color[cur]
                        queue.append(v)

        return True

    @property
    def is_complete_bipartite(self) -> bool:
        """
        Check if the graph is complete bipartite
        """
        if self.is_empty:
            return False

        color = {v: -1 for v in self.vertices}

        for u in self.vertices:
            if color[u] != -1:
                continue

            color[u] = 0
            queue = deque([u])

            while queue:
                cur = queue.popleft()
                for v in self.adj_list.get(cur, []):
                    if color[v] != -1:
                        if color[v] == color[cur]:
                            return False
                    else:
                        color[v] = 1 - color[cur]
                        queue.append(v)

        left = [u for u in self.vertices if color[u] == 0]
        right = [u for u in self.vertices if color[u] == 1]

        if not left or not right:
            return False

        return all((v in self.adj_list[u] for v in right) for u in left)

    @property
    def num_connected_components(self) -> int:
        """
        Count number of connected components in the graph
        """
        if self.is_empty:
            return 0

        res = 0
        visited = {v: False for v in self.vertices}

        for u in self.vertices:
            if visited[u]:
                continue

            res += 1
            queue = deque([u])

            while queue:
                cur = queue.popleft()
                for v in self.adj_list.get(cur, []):
                    if visited[v] == False:
                        visited[v] = True
                        queue.append(v)

        return res

    def traverse(self, start, method="bfs") -> list:
        """
        Traverse the graph with method is either 'bfs' or 'dfs'
        """
        if self.is_empty or start not in self.vertices or method not in ("dfs", "bfs"):
            return []

        res = []
        visited = {start}

        if method == "bfs":
            queue = deque([start])

            while queue:
                cur = queue.popleft()
                res.append(cur)

                for v in self.adj_list.get(cur, []):
                    if v in visited:
                        continue

                    queue.append(v)
                    visited.add(v)
        elif method == "dfs":
            stack = [start]

            while stack:
                cur = stack.pop()
                res.append(cur)

                for v in self.adj_list.get(cur, []):
                    if v in visited:
                        continue

                    stack.append(v)
                    visited.add(v)

        return res

    @property
    def euler_path_circuit(self) -> tuple[str | None, list]:
        """
        Check if the graph has Euler path or circuit

        Return:
            (type, []): 'type' is 'path' or 'circuit' or None, and '[]' is the list when traverse this Euler path or cicuit
        """
        if self.is_empty:
            return (None, [])

        if self.is_directed:
            if not all(
                abs(self.in_degree(u) - self.out_degree(u)) <= 1 for u in self.vertices
            ):
                return (None, [])

            starts = [
                u for u in self.vertices if self.out_degree(u) == self.in_degree(u) + 1
            ]
            ends = [
                u for u in self.vertices if self.in_degree(u) == self.out_degree(u) + 1
            ]

            if len(starts) == 1 and len(ends) == 1:
                type = "path"
                start = starts[0]
            elif len(starts) == 0 and len(ends) == 0:
                type = "circuit"
                start = next(
                    (u for u in self.vertices if self.out_degree(u) > 0), starts[0]
                )
            else:
                return (None, [])

            res = []
            remain = {v: list(self.adj_list[v]) for v in self.vertices}
            stack = [start]

            while stack:
                cur = stack[-1]

                if remain[cur]:
                    u = remain[cur].pop()
                    stack.append(u)
                else:
                    res.append(stack.pop())

            res.reverse()

            if (type == "path" and len(res) == self.num_vertices) or (
                type == "circuit" and len(res) == self.num_vertices + 1
            ):
                return (type, res)
        else:
            odd_degree_vertices = [u for u in self.vertices if self.degree(u) % 2 == 1]
            if len(odd_degree_vertices) == 2:
                type = "path"
                start = self.vertices[0]
            elif len(odd_degree_vertices) == 0:
                type = "circuit"
                start = next((u for u in self.vertices if self.degree(u) > 0), None)
            else:
                return (None, [])

            res = []
            remain = {v: list(self.adj_list[v]) for v in self.vertices}
            stack = [start]

            while stack:
                cur = stack[-1]

                if remain[cur]:
                    u = remain[cur].pop()
                    remain[u].remove(cur)
                    stack.append(u)
                else:
                    res.append(stack.pop())

            res.reverse()

            if (type == "path" and len(res) == self.num_vertices) or (
                type == "circuit" and len(res) == self.num_vertices + 1
            ):
                return (type, res)

        return (None, [])


if __name__ == "__main__":
    SAMPLE_ADJ_LIST = {1: [2, 3], 2: [1, 3], 3: [1, 2]}
    g = Graph(SAMPLE_ADJ_LIST)

    print(f"Number of connected components: {g.num_connected_components}")
    print(g.euler_path_circuit)
