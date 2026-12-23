# MTH00050-Lab - Combinatorial Mathematics

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-None%20%28stdlib%29-brightgreen)](pyproject.toml)
[![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Lint](https://img.shields.io/badge/Lint-ruff-D7FF64?logo=ruff&logoColor=black)](https://docs.astral.sh/ruff/)

Clean, pure-Python implementations and unit tests for **Graph**, **Binary Search Tree (BST)**, and **Flow Network** data structures and algorithms, prepared for the **MTH00050 - Combinatorial Mathematics** course at **HCMUS**.

> [!NOTE]
> **Disclaimer:** This repository and its materials are intended for educational and research purposes only. Parts of the implementation, tests, and documentation were developed with AI guidance from **Gemini Neon**.

---

## Table of contents

- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Usage and testing](#usage-and-testing)
- [Algorithm complexity overview](#algorithm-complexity-overview)
- [API reference](#api-reference)
    - [1. Graph module (`graph`)](#1-graph-module-graph)
        - [Class `Graph`](#class-graph)
        - [Class `WeightGraph`](#class-weightgraph)
        - [Path finding (`graph.utils.path`)](#path-finding-graphutilspath)
        - [Minimum spanning tree (`graph.utils.minimum_spanning_tree`)](#minimum-spanning-tree-graphutilsminimum_spanning_tree)
    - [2. Binary search tree module (`bst`)](#2-binary-search-tree-module-bst)
        - [Class `BST`](#class-bst)
        - [BST reconstruction (`bst.utils.build_tree`)](#bst-reconstruction-bstutilsbuild_tree)
    - [3. Flow network module (`network`)](#3-flow-network-module-network)
        - [Class `Network`](#class-network)
        - [Max-flow and min-cut (`network.utils.max_flow_min_cut`)](#max-flow-and-min-cut-networkutilsmax_flow_min_cut)

---

## Project structure

```text
MTH00050-Lab/
├── bst/
│   ├── utils/
│   │   ├── __init__.py
│   │   └── build_tree.py             # BST reconstruction (in+pre, in+post, pre+post)
│   ├── __init__.py
│   ├── binary_search_tree.py         # BST class implementation
│   └── main.py                       # Demo entry point for BST module
├── graph/
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── minimum_spanning_tree.py  # Prim & Kruskal MST algorithms (with required edges)
│   │   └── path.py                   # BFS/DFS path finding & Dijkstra shortest path
│   ├── __init__.py
│   ├── graph.py                      # Unweighted graph & structural predicates
│   ├── weight_graph.py               # Weighted graph implementation
│   └── main.py                       # Demo entry point for graph module
├── network/
│   ├── utils/
│   │   ├── __init__.py
│   │   └── max_flow_min_cut.py       # Ford-Fulkerson, Edmonds-Karp & Min-Cut
│   ├── __init__.py
│   ├── network.py                    # Capacitated flow network implementation
│   └── main.py                       # Demo entry point for network module
├── tests/
│   ├── test_bst.py                   # Unit tests for BST & reconstruction
│   ├── test_graph.py                 # Unit tests for Graph, paths, and MST
│   └── test_network.py               # Unit tests for Network, max-flow, and min-cut
├── .gitignore
├── pyproject.toml                    # Project metadata, dependencies, pytest & ruff config
└── README.md
```

---

## Getting started

Clone the repository:

```bash
git clone https://github.com/LeatuyrBertyk/MTH00050-Lab.git
cd MTH00050-Lab
```

All packaging metadata and optional development dependencies are managed solely in [`pyproject.toml`](pyproject.toml). Core modules require **Python 3.10+** and use only the Python standard library (zero runtime dependencies).

Set up a local environment with **one** of the following:

<details open>
<summary><b>pip / venv (Recommended)</b></summary>

```bash
python -m venv .venv
source .venv/bin/activate         # Windows: .venv\Scripts\activate
pip install -e ".[dev]"           # Use `pip install -e .` for runtime only
```

</details>

<details>
<summary><b>uv</b></summary>

```bash
uv venv
source .venv/bin/activate         # Windows: .venv\Scripts\activate
uv pip install -e ".[dev]"
```

</details>

<details>
<summary><b>Conda</b></summary>

```bash
conda create -n mth00050-lab python=3.11 -y
conda activate mth00050-lab
pip install -e ".[dev]"
```

</details>

---

## Usage and testing

### Run module demos

```bash
# Graph algorithms demo (BFS, Dijkstra, Hierholzer Euler trail, Kruskal & Prim MST)
python -m graph.main

# Binary Search Tree demo (insert, traversals, reconstruction)
python -m bst.main

# Flow Network demo (Ford-Fulkerson, Edmonds-Karp, Min-Cut)
python -m network.main
```

### Run tests and linter

```bash
pytest
ruff check .
```

---

## Algorithm complexity overview

| Module    | Function / Method                             | Algorithm / Technique                            | Time Complexity                                              |
| :-------- | :-------------------------------------------- | :----------------------------------------------- | :----------------------------------------------------------- |
| `graph`   | `Graph.traverse`                              | BFS / Iterative DFS                              | $O(V + E)$                                                   |
| `graph`   | `Graph.euler_path_circuit(..., "hierholzer")` | Hierholzer's algorithm                           | $O(V + E)$ (directed) / $O(V + E \cdot \Delta)$ (undirected) |
| `graph`   | `Graph.euler_path_circuit(..., "fleury")`     | Fleury's algorithm (DFS bridge check)            | $O(E(V + E))$                                                |
| `graph`   | `find_path`                                   | BFS / Iterative DFS                              | $O(V + E)$                                                   |
| `graph`   | `dijkstra`                                    | Dijkstra (binary heap)                           | $O((V + E) \log V)$                                          |
| `graph`   | `prim`                                        | Prim (binary heap + required edges)              | $O((V + E) \log V)$                                          |
| `graph`   | `kruskal`                                     | Kruskal (DSU with path compression & union size) | $O(E \log E)$                                                |
| `bst`     | `BST.add`                                     | Recursive BST insertion                          | $O(h)$ ($O(\log n)$ balanced, $O(n)$ worst)                  |
| `bst`     | `BST.traverse`                                | Recursive in/pre/post-order                      | $O(n)$                                                       |
| `bst`     | `in_pre` / `in_post`                          | Hash-indexed divide and conquer                  | $O(n)$                                                       |
| `bst`     | `pre_post`                                    | Sort keys + `in_post`                            | $O(n \log n)$                                                |
| `network` | `max_flow(..., "ford-fulkerson")`             | Ford-Fulkerson (DFS augmenting paths)            | $O(E \cdot \lvert f^* \rvert)$                               |
| `network` | `max_flow(..., "edmonds-karp")`               | Edmonds-Karp (BFS shortest augmenting paths)     | $O(V E^2)$                                                   |
| `network` | `min_cut`                                     | Edmonds-Karp + residual reachability BFS         | $O(V E^2)$                                                   |

---

## API reference

All public classes and functions can be imported either from their defining submodules or directly from the top-level packages (`from graph import ...`, `from bst import ...`, `from network import ...`).

---

### 1. Graph module (`graph`)

#### Class `Graph`

Defined in [`graph/graph.py`](graph/graph.py). Represents an unweighted directed or undirected graph constructed from an adjacency list.

```python
class Graph:
    def __init__(self, adj_list: dict[Any, list[Any]] | None = None) -> None
```

- **Parameters:**
    - `adj_list` (`dict[Any, list[Any]] | None`, default `None`): Mapping from each vertex to its list of adjacent vertices. Neighbor vertices omitted from top-level keys are added automatically with empty neighbor lists. If `None` or empty, initializes an empty graph.
- **Attributes:**

| Attribute      | Type                                      | Description                                                             |
| :------------- | :---------------------------------------- | :---------------------------------------------------------------------- |
| `is_empty`     | `bool`                                    | `True` if the graph has no vertices.                                    |
| `adj_list`     | `dict[Any, list[Any]]`                    | Defensive copy of the adjacency list.                                   |
| `vertices`     | `list[Any]`                               | Ordered list of vertices in the graph.                                  |
| `num_vertices` | `int`                                     | Number of vertices $\lvert V \rvert$.                                   |
| `adj_matrix`   | `list[list[int]]`                         | $\lvert V \rvert \times \lvert V \rvert$ binary adjacency matrix.       |
| `is_directed`  | `bool`                                    | `True` if `adj_matrix` is asymmetric; `False` otherwise.                |
| `edges`        | `list[tuple[Any, Any] \| frozenset[Any]]` | Unique edges (`(u, v)` if directed, `frozenset({u, v})` if undirected). |
| `num_edges`    | `int`                                     | Number of unique edges $\lvert E \rvert$.                               |
| `leaves`       | `list[Any]`                               | Vertices whose adjacency list length equals `1`.                        |
| `isolated`     | `list[Any]`                               | Vertices whose adjacency list length equals `0`.                        |

##### Degree methods

```python
def degree(self, u: Any) -> int
```

Returns the degree of vertex `u` (or out-degree if directed). Returns `0` if the graph is empty or `u` is not in the graph.

```python
def in_degree(self, u: Any) -> int
```

Returns the number of incoming edges to vertex `u` in a directed graph. Returns `0` if the graph is empty, undirected, or does not contain `u`.

```python
def out_degree(self, u: Any) -> int
```

Returns the number of outgoing edges from vertex `u` in a directed graph. Returns `0` if the graph is empty, undirected, or does not contain `u`.

##### Structural properties

```python
@property
def is_complete(self) -> bool
```

Checks whether every pair of distinct vertices is adjacent ($K_n$). Returns `False` for an empty graph.

```python
@property
def is_circular(self) -> bool
```

Checks whether the graph forms a single cycle ($C_n$, with $n \ge 3$ for undirected graphs; every vertex has out-degree 1 and forms a single directed cycle for directed graphs).

```python
@property
def is_star(self) -> bool
```

Checks whether an undirected graph is a star graph ($S_n$): one center vertex connected to all $n - 1$ leaf vertices of degree 1 (including $K_2$). Returns `False` for empty, single-vertex, or directed graphs.

```python
@property
def is_wheel(self) -> bool
```

Checks whether an undirected graph is a wheel graph ($W_n$, $n \ge 4$): one hub connected to all $n - 1$ rim vertices, where the rim vertices form a single cycle of length $n - 1$.

```python
@property
def is_connected(self) -> bool
```

Runs BFS from `self.vertices[0]` and returns `True` if all vertices are reachable. Returns `False` if the graph is empty.

```python
@property
def is_bipartite(self) -> bool
```

Performs BFS 2-coloring across all connected components and returns `True` if no edge connects two vertices of the same color.

```python
@property
def is_complete_bipartite(self) -> bool
```

Checks whether an undirected graph is complete bipartite ($K_{m,n}$ with $m, n \ge 1$): the graph is 2-colorable into non-empty partitions $(L, R)$ and every vertex in $L$ is adjacent to every vertex in $R$.

```python
@property
def num_connected_components(self) -> int
```

Counts and returns the total number of connected components via BFS (`0` if the graph is empty).

##### Traversal and Eulerian trail methods

```python
def traverse(
    self,
    start: Any,
    method: Literal["bfs", "dfs"] = "bfs",
) -> list[Any]
```

Traverses reachable vertices starting from `start`.

- **Parameters:**
    - `start` (`Any`): Starting vertex.
    - `method` (`Literal["bfs", "dfs"]`, default `"bfs"`): `"bfs"` (queue-based Breadth-First Search) or `"dfs"` (stack-based Depth-First Search).
- **Returns:** Ordered list of visited vertices, or `[]` if the graph is empty, `start` is absent, or `method` is invalid.

```python
def euler_path_circuit(
    self,
    method: Literal["hierholzer", "fleury"] = "hierholzer",
) -> tuple[Literal["path", "circuit"] | None, list[Any]]
```

Determines whether an Eulerian path or Eulerian circuit exists and constructs it using **Hierholzer's** or **Fleury's** algorithm.

- **Parameters:**
    - `method` (`Literal["hierholzer", "fleury"]`, default `"hierholzer"`):
        - `"hierholzer"`: Stack-based Hierholzer's algorithm.
        - `"fleury"`: Bridge-avoiding Fleury's algorithm using DFS reachability checks.
- **Returns:**
    - `("circuit", trail)` if every vertex has even degree (undirected) or `in_degree == out_degree` (directed) and all edges are covered in one closed trail.
    - `("path", trail)` if exactly 2 vertices have odd degree (undirected), or exactly one vertex has `out - in == 1` and one has `in - out == 1` (directed), covering all edges.
    - `(None, [])` if no Eulerian trail/circuit exists, the graph is empty, or `method` is invalid.

---

#### Class `WeightGraph`

Defined in [`graph/weight_graph.py`](graph/weight_graph.py). Represents a weighted graph built from an edge list.

```python
class WeightGraph:
    def __init__(
        self,
        edge_list: list[tuple[Any, Any, float]] | None = None,
        directed: bool = True,
    ) -> None
```

- **Parameters:**
    - `edge_list` (`list[tuple[Any, Any, float]] | None`, default `None`): List of `(u, v, weight)` tuples.
    - `directed` (`bool`, default `True`): If `True`, stores `(v, w)` only in `adj_list[u]`. If `False`, stores both `(u -> v)` and `(v -> u)` in `adj_list`.
- **Attributes:**

| Attribute         | Type                                        | Description                                        |
| :---------------- | :------------------------------------------ | :------------------------------------------------- |
| `is_empty`        | `bool`                                      | `True` if `edge_list` is empty or `None`.          |
| `is_directed`     | `bool`                                      | Whether `adj_list` stores directed edges.          |
| `edges`           | `list[tuple[Any, Any, float]]`              | Copy of input weighted edges.                      |
| `num_edges`       | `int`                                       | Total number of edges in `edges`.                  |
| `negative_weight` | `bool`                                      | `True` if any edge has `weight < 0`.               |
| `adj_list`        | `defaultdict[Any, list[tuple[Any, float]]]` | Weighted adjacency list `u -> [(v, w), ...]`.      |
| `vertices`        | `list[Any]`                                 | Unique vertices in first-seen order.               |
| `num_vertices`    | `int`                                       | Total number of unique vertices $\lvert V \rvert$. |

---

#### Path finding (`graph.utils.path`)

Defined in [`graph/utils/path.py`](graph/utils/path.py).

```python
def find_path(
    graph: Graph,
    start: Any,
    end: Any,
    method: Literal["bfs", "dfs"] = "bfs",
) -> tuple[bool, list[Any]]
```

Finds a path from `start` to `end` in an unweighted `Graph`.

- **Parameters:**
    - `graph` (`Graph`): Unweighted graph instance.
    - `start` (`Any`): Source vertex.
    - `end` (`Any`): Target vertex.
    - `method` (`Literal["bfs", "dfs"]`, default `"bfs"`): `"bfs"` guarantees the minimum-hop shortest path; `"dfs"` returns a valid depth-first path.
- **Returns:**
    - `(True, path)` where `path` is the vertex list `[start, ..., end]` (returns `(True, [start])` when `start == end`).
    - `(False, [])` if unreachable or inputs are invalid.

```python
def dijkstra(
    graph: WeightGraph,
    start: Any,
    end: Any,
) -> tuple[float | None, list[Any]]
```

Computes the minimum-weight path from `start` to `end` using **Dijkstra's algorithm** with a min-heap priority queue.

- **Parameters:**
    - `graph` (`WeightGraph`): Weighted graph with **non-negative** edge weights.
    - `start` (`Any`): Source vertex.
    - `end` (`Any`): Destination vertex.
- **Returns:**
    - `(total_cost, path)` with `total_cost` as `float` and `path` as `[start, ..., end]`. Returns `(0.0, [start])` when `start == end`.
    - `(None, [])` if `graph.is_empty`, `graph.negative_weight` is `True`, either endpoint is absent, or `end` is unreachable.

---

#### Minimum spanning tree (`graph.utils.minimum_spanning_tree`)

Defined in [`graph/utils/minimum_spanning_tree.py`](graph/utils/minimum_spanning_tree.py). All MST functions treat `graph.edges` as undirected and support optional `required_edges` constraints.

```python
def find_mst(
    graph: WeightGraph,
    method: Literal["kruskal", "prim"] = "kruskal",
    start: Any = None,
    required_edges: list[tuple[Any, Any]] | None = None,
) -> tuple[float | None, list[tuple[Any, Any, float]]]
```

Unified dispatcher to compute a Minimum Spanning Tree via Kruskal's or Prim's algorithm.

- **Parameters:**
    - `graph` (`WeightGraph`): Input weighted graph.
    - `method` (`Literal["kruskal", "prim"]`, default `"kruskal"`): MST algorithm to invoke.
    - `start` (`Any`, default `None`): Starting vertex for Prim's algorithm (defaults to `graph.vertices[0]`). Ignored by Kruskal.
    - `required_edges` (`list[tuple[Any, Any]] | None`, default `None`): Undirected edge pairs `(u, v)` that must be included in the spanning tree.
- **Returns:** `(total_cost, mst_edges)` where each edge is `(u, v, weight)` with `u <= v`, or `(None, [])` if no valid spanning tree exists.

```python
def prim(
    graph: WeightGraph,
    start: Any,
    required_edges: list[tuple[Any, Any]] | None = None,
) -> tuple[float | None, list[tuple[Any, Any, float]]]
```

Computes a Minimum Spanning Tree starting from `start` using **Prim's algorithm**.

- **Details:** Builds an undirected adjacency view from `graph.edges` (keeping the minimum weight for parallel edges). When `required_edges` is provided, verifies that every required edge exists and that they are acyclic, then prioritizes them ahead of regular edges in the heap while summing true edge weights.
- **Parameters:**
    - `graph` (`WeightGraph`): Input weighted graph.
    - `start` (`Any`): Starting vertex.
    - `required_edges` (`list[tuple[Any, Any]] | None`, default `None`): Edges forced into the MST.
- **Returns:** `(total_cost, mst_edges)` or `(None, [])` if the graph is empty/disconnected, `start` is missing, or `required_edges` are invalid/cyclic.

```python
def kruskal(
    graph: WeightGraph,
    required_edges: list[tuple[Any, Any]] | None = None,
) -> tuple[float | None, list[tuple[Any, Any, float]]]
```

Computes a Minimum Spanning Tree using **Kruskal's algorithm** backed by a Disjoint Set Union (Union-Find with path compression and union by size).

- **Details:** Pre-unites any `required_edges` before greedily processing remaining edges sorted by `(weight, u, v)`.
- **Parameters:**
    - `graph` (`WeightGraph`): Input weighted graph.
    - `required_edges` (`list[tuple[Any, Any]] | None`, default `None`): Edges forced into the MST.
- **Returns:** `(total_cost, mst_edges)` or `(None, [])` if the graph is empty/disconnected or `required_edges` cannot form part of a valid spanning tree.

---

### 2. Binary search tree module (`bst`)

#### Class `BST`

Defined in [`bst/binary_search_tree.py`](bst/binary_search_tree.py). Represents a recursive node-based Binary Search Tree with unique comparable keys.

```python
class BST:
    def __init__(
        self,
        val: Any = None,
        left: BST | None = None,
        right: BST | None = None,
    ) -> None
```

- **Parameters / Attributes:**
    - `val` (`Any`, default `None`): Node key (`None` denotes an empty tree).
    - `left` (`BST | None`, default `None`): Left child subtree (keys strictly less than `val`).
    - `right` (`BST | None`, default `None`): Right child subtree (keys strictly greater than `val`).

```python
def add(self, val: Any) -> None
```

Inserts `val` into the BST while preserving the BST ordering invariant.

- **Parameters:**
    - `val` (`Any`): Comparable key to insert (`None` is ignored).
- **Raises:** `ValueError` if `val` already exists in the tree.

```python
def traverse(
    self,
    method: Literal["in", "pre", "post"] = "in",
) -> list[Any]
```

Traverses the BST and returns the visited keys as a list.

- **Parameters:**
    - `method` (`Literal["in", "pre", "post"]`, default `"in"`):
        - `"in"`: Left -> Root -> Right (sorted ascending order)
        - `"pre"`: Root -> Left -> Right
        - `"post"`: Left -> Right -> Root
- **Returns:** List of node values (`[]` if the tree is empty).
- **Raises:** `ValueError` if `method` is not one of `"in"`, `"pre"`, or `"post"`.

---

#### BST reconstruction (`bst.utils.build_tree`)

Defined in [`bst/utils/build_tree.py`](bst/utils/build_tree.py). Reconstructs a `BST` from any two of its three depth-first traversal sequences.

```python
def in_pre(in_order: list[Any], pre_order: list[Any]) -> BST | None
```

Reconstructs a `BST` from its **in-order** and **pre-order** traversal sequences.

- **Parameters:**
    - `in_order` (`list[Any]`): In-order sequence of unique keys.
    - `pre_order` (`list[Any]`): Pre-order sequence of the same keys.
- **Returns:** Root `BST` node of the reconstructed tree.
- **Raises:** `ValueError` if either sequence is empty, lengths differ, or elements are duplicated/mismatched.

```python
def in_post(in_order: list[Any], post_order: list[Any]) -> BST | None
```

Reconstructs a `BST` from its **in-order** and **post-order** traversal sequences.

- **Parameters:**
    - `in_order` (`list[Any]`): In-order sequence of unique keys.
    - `post_order` (`list[Any]`): Post-order sequence of the same keys.
- **Returns:** Root `BST` node of the reconstructed tree.
- **Raises:** `ValueError` if either sequence is empty, lengths differ, or elements are duplicated/mismatched.

```python
def pre_post(pre_order: list[Any], post_order: list[Any]) -> BST | None
```

Reconstructs a `BST` from its **pre-order** and **post-order** traversal sequences.

- **Details:** Unlike general binary trees, a BST's in-order traversal is uniquely determined as `sorted(pre_order)`. This function derives `in_order` by sorting and delegates reconstruction to `in_post(in_order, post_order)`.
- **Parameters:**
    - `pre_order` (`list[Any]`): Pre-order sequence of unique comparable keys.
    - `post_order` (`list[Any]`): Post-order sequence of the same keys.
- **Returns:** Root `BST` node of the reconstructed tree.
- **Raises:** `ValueError` if either sequence is empty, lengths differ, or elements are duplicated/mismatched.

---

### 3. Flow network module (`network`)

#### Class `Network`

Defined in [`network/network.py`](network/network.py). Represents a directed capacitated flow network supporting arbitrary hashable vertex labels (integers, strings, etc.).

```python
class Network:
    def __init__(
        self,
        edge_list: list[tuple[Any, Any, float]] | None = None,
    ) -> None
```

- **Parameters:**
    - `edge_list` (`list[tuple[Any, Any, float]] | None`, default `None`): Directed edges `(u, v, capacity)` where `capacity >= 0`. Parallel edges between the same `(u, v)` accumulate in `adj_matrix` and residual graphs.
- **Raises:** `ValueError` if any edge has a negative capacity (`capacity < 0`).
- **Attributes:**

| Attribute      | Type                                        | Description                                               |
| :------------- | :------------------------------------------ | :-------------------------------------------------------- |
| `is_empty`     | `bool`                                      | `True` if `edge_list` is empty or `None`.                 |
| `edges`        | `list[tuple[Any, Any, float]]`              | Copy of directed capacitated edges.                       |
| `num_edges`    | `int`                                       | Total number of directed edges.                           |
| `adj_list`     | `defaultdict[Any, list[tuple[Any, float]]]` | Adjacency list `u -> [(v, capacity), ...]`.               |
| `vertices`     | `list[Any]`                                 | Unique vertices in first-seen order.                      |
| `num_vertices` | `int`                                       | Total number of unique vertices $\lvert V \rvert$.        |
| `vertex_index` | `dict[Any, int]`                            | Mapping from vertex label to matrix index.                |
| `adj_matrix`   | `list[list[float]]`                         | $\lvert V \rvert \times \lvert V \rvert$ capacity matrix. |

---

#### Max-flow and min-cut (`network.utils.max_flow_min_cut`)

Defined in [`network/utils/max_flow_min_cut.py`](network/utils/max_flow_min_cut.py).

```python
def max_flow(
    network: Network,
    s: Any,
    t: Any,
    method: Literal["ford-fulkerson", "edmonds-karp"] = "ford-fulkerson",
) -> float
```

Computes the maximum flow from source `s` to sink `t` in a flow network using residual graphs (with both forward and reverse residual edges).

- **Parameters:**
    - `network` (`Network`): Directed flow network.
    - `s` (`Any`): Source vertex.
    - `t` (`Any`): Sink vertex.
    - `method` (`Literal["ford-fulkerson", "edmonds-karp"]`, default `"ford-fulkerson"`):
        - `"ford-fulkerson"`: Finds augmenting paths via DFS.
        - `"edmonds-karp"`: Finds shortest (minimum-edge) augmenting paths via BFS.
- **Returns:** Maximum flow value as `float`, or `0.0` if the network is empty, `s == t`, either vertex is absent, `method` is invalid, or `t` is unreachable from `s`.

```python
def min_cut(
    network: Network,
    s: Any,
    t: Any,
) -> list[tuple[Any, Any, float]]
```

Finds a minimum $s$ - $t$ cut by applying the **Max-Flow Min-Cut Theorem** (Edmonds-Karp).

- **Details:** Saturates the network using Edmonds-Karp, finds the set $S$ of vertices still reachable from `s` in the final residual graph, and returns all original edges $(u, v, w)$ crossing from $u \in S$ to $v \notin S$. The sum of capacities of the returned edges equals `max_flow(network, s, t)`.
- **Parameters:**
    - `network` (`Network`): Directed flow network.
    - `s` (`Any`): Source vertex.
    - `t` (`Any`): Sink vertex.
- **Returns:** List of `(u, v, capacity)` edges forming a minimum $s$ - $t$ cut, or `[]` if the network is empty, `s == t`, or either vertex is absent.
