from collections import defaultdict
from typing import Any


class Graph:
    def __init__(self, graph: dict[Any, list[Any]] | None = None) -> None:
        self.graph: dict[Any, list[Any]] = graph if graph else defaultdict(list)

    def add_edge(self, u: int, v: int) -> None:
        self.graph[u].append(v)
        self.graph[v].append(u)

    def remove_edge(self, u: int, v: int) -> None:
        self.graph[u].remove(v)
        self.graph[v].remove(u)

    def dfs_count(self, u: int, visited: set[Any]) -> int:
        visited.add(u)
        count = 1
        for v in self.graph.get(u, []):
            if v not in visited:
                count += self.dfs_count(v, visited)

        return count

    def is_valid_next_edge(self, u: int, v: int) -> bool:
        if len(self.graph[u]) == 1:
            return True

        count1 = self.dfs_count(u, set())

        self.remove_edge(u, v)
        count2 = self.dfs_count(u, set())

        self.add_edge(u, v)

        return count1 <= count2

    def find_euler_util(self, u: int, path: list[Any]) -> None:
        for v in self.graph.get(u, []):
            if self.is_valid_next_edge(u, v):
                path.append((u, v))
                self.remove_edge(u, v)
                self.find_euler_util(v, path)
                break

    def fleury(self, edges: list[tuple[Any, Any]]) -> tuple[bool, list[Any]]:
        for u, v in edges:
            self.add_edge(u, v)

        odd_vertices = [u for u in self.graph if len(self.graph[u]) % 2 == 1]

        if len(odd_vertices) not in (0, 2):
            return (False, [])

        if len(odd_vertices) == 2:
            start = odd_vertices[0]
        else:
            start = next((u for u in self.graph if len(self.graph[u]) > 0), None)

        if start is None:
            return (False, [])

        path = []
        self.find_euler_util(start, path)

        return (True, path)


if __name__ == "__main__":
    edges = [(0, 1), (0, 2), (1, 2), (2, 3)]

    g = Graph()
    result = g.fleury(edges)

    print(result)
