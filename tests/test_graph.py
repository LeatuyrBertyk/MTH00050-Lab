"""Unit tests for the graph package (Graph, WeightGraph, paths, MST)."""

from typing import Literal

from graph import (
    Graph,
    WeightGraph,
    dijkstra,
    find_mst,
    find_path,
    kruskal,
    prim,
)


class TestGraphProperties:
    """Tests for unweighted Graph attributes, degrees, and structural properties."""

    def test_empty_graph(self) -> None:
        g = Graph()
        assert g.is_empty is True
        assert g.num_vertices == 0
        assert g.num_edges == 0
        assert g.vertices == []
        assert g.degree(1) == 0
        assert g.is_complete is False
        assert g.is_connected is False
        assert g.num_connected_components == 0
        assert g.traverse(1) == []
        assert g.euler_path_circuit() == (None, [])
        assert g.euler_path_circuit(method="fleury") == (None, [])

    def test_undirected_degrees_and_special_graphs(self) -> None:
        # Complete graph K4 (also Wheel W4)
        k4 = Graph(
            {
                1: [2, 3, 4],
                2: [1, 3, 4],
                3: [1, 2, 4],
                4: [1, 2, 3],
            }
        )
        assert k4.is_directed is False
        assert k4.num_vertices == 4
        assert k4.num_edges == 6
        assert k4.degree(1) == 3
        assert k4.in_degree(1) == 0
        assert k4.out_degree(1) == 0
        assert k4.is_complete is True
        assert k4.is_wheel is True
        assert k4.is_connected is True
        assert k4.is_bipartite is False

        # Cycle graph C4 (also complete bipartite K_{2,2})
        c4 = Graph(
            {
                1: [2, 4],
                2: [1, 3],
                3: [2, 4],
                4: [3, 1],
            }
        )
        assert c4.is_circular is True
        assert c4.is_bipartite is True
        assert c4.is_complete_bipartite is True
        assert c4.is_complete is False

        # Path P4 is bipartite but NOT complete bipartite
        p4 = Graph({1: [2], 2: [1, 3], 3: [2, 4], 4: [3]})
        assert p4.is_bipartite is True
        assert p4.is_complete_bipartite is False

        # Star graph S4 (1 center, 3 leaves)
        s4 = Graph({0: [1, 2, 3], 1: [0], 2: [0], 3: [0]})
        assert s4.is_star is True
        assert s4.is_bipartite is True
        assert s4.is_complete_bipartite is True
        assert set(s4.leaves) == {1, 2, 3}

        # Wheel graph W5 (hub 0 + 4-cycle rim 1-2-3-4-1)
        w5 = Graph(
            {
                0: [1, 2, 3, 4],
                1: [0, 2, 4],
                2: [0, 1, 3],
                3: [0, 2, 4],
                4: [0, 3, 1],
            }
        )
        assert w5.is_wheel is True
        assert w5.is_star is False

    def test_directed_degrees_and_components(self) -> None:
        dg = Graph({1: [2, 3], 2: [3], 3: []})
        assert dg.is_directed is True
        assert dg.out_degree(1) == 2
        assert dg.in_degree(1) == 0
        assert dg.in_degree(3) == 2
        assert dg.out_degree(3) == 0

        disconnected = Graph({1: [2], 2: [1], 3: [4], 4: [3], 5: []})
        assert disconnected.is_connected is False
        assert disconnected.num_connected_components == 3
        assert disconnected.isolated == [5]

    def test_traverse_and_euler(self) -> None:
        g = Graph({1: [2, 3], 2: [1, 3], 3: [1, 2]})
        assert g.traverse(1, "bfs") == [1, 2, 3]
        assert set(g.traverse(1, "dfs")) == {1, 2, 3}

        methods: tuple[Literal["hierholzer", "fleury"], ...] = (
            "hierholzer",
            "fleury",
        )

        # Undirected Euler circuit (K3)
        for method in methods:
            kind, trail = g.euler_path_circuit(method=method)
            assert kind == "circuit"
            assert len(trail) == g.num_edges + 1
            assert trail[0] == trail[-1]
            used = [
                frozenset((u, v)) for u, v in zip(trail, trail[1:], strict=False)
            ]
            assert set(used) == set(g.edges)

        # Undirected Euler path with bridge listed first (from triangle + tail)
        bridge_graph = Graph({0: [1, 2], 1: [0, 2], 2: [3, 0, 1], 3: [2]})
        original_adj = {u: list(nbrs) for u, nbrs in bridge_graph.adj_list.items()}
        for method in methods:
            kind, trail = bridge_graph.euler_path_circuit(method=method)
            assert kind == "path"
            assert len(trail) == bridge_graph.num_edges + 1
            used = [
                frozenset((u, v)) for u, v in zip(trail, trail[1:], strict=False)
            ]
            assert set(used) == set(bridge_graph.edges)
            assert bridge_graph.adj_list == original_adj

        # Directed Euler circuit
        dir_cycle = Graph({1: [2], 2: [3], 3: [1]})
        for method in methods:
            kind, trail = dir_cycle.euler_path_circuit(method=method)
            assert kind == "circuit"
            assert trail == [1, 2, 3, 1]

        # Directed Euler path with dead-end edge listed before cycle edge
        dir_path = Graph({1: [3, 2], 2: [1], 3: []})
        for method in methods:
            kind, trail = dir_path.euler_path_circuit(method=method)
            assert kind == "path"
            assert trail == [1, 2, 1, 3]

        # Disconnected even-degree graph has no Eulerian trail
        disconnected_euler = Graph(
            {
                1: [2, 3],
                2: [1, 3],
                3: [1, 2],
                4: [5, 6],
                5: [4, 6],
                6: [4, 5],
            }
        )
        for method in methods:
            assert disconnected_euler.euler_path_circuit(method=method) == (None, [])


class TestPathsAndMST:
    """Tests for BFS/DFS path finding, Dijkstra, Prim, and Kruskal."""

    def test_find_path_bfs_and_dfs(self) -> None:
        g = Graph({1: [2, 3], 2: [4], 3: [4, 5], 4: [5], 5: []})
        found, path = find_path(g, 1, 5, method="bfs")
        assert found is True
        assert path == [1, 3, 5]

        found_dfs, path_dfs = find_path(g, 1, 5, method="dfs")
        assert found_dfs is True
        assert path_dfs[0] == 1 and path_dfs[-1] == 5

        assert find_path(g, 1, 1) == (True, [1])
        assert find_path(g, 5, 1) == (False, [])

    def test_dijkstra(self) -> None:
        wg = WeightGraph([(1, 2, 1), (2, 5, 4), (1, 5, 7)])
        cost, path = dijkstra(wg, 1, 5)
        assert cost == 5.0
        assert path == [1, 2, 5]
        assert dijkstra(wg, 1, 1) == (0.0, [1])
        assert dijkstra(wg, 5, 1) == (None, [])

        neg_graph = WeightGraph([(1, 2, -3), (2, 3, 1)])
        assert neg_graph.negative_weight is True
        assert dijkstra(neg_graph, 1, 3) == (None, [])

    def test_kruskal_and_prim_mst(self) -> None:
        # 5-vertex graph testing deeper DSU trees and undirected Prim
        edges = [
            (1, 2, 2),
            (2, 3, 3),
            (3, 4, 1),
            (4, 5, 4),
            (1, 5, 10),
            (1, 3, 5),
            (2, 4, 6),
        ]
        wg = WeightGraph(edges)

        k_cost, k_mst = kruskal(wg)
        p_cost, p_mst = prim(wg, start=5)
        assert k_cost == 10.0
        assert p_cost == 10.0
        assert len(k_mst) == 4
        assert len(p_mst) == 4

        # Required edge forcing suboptimal edge (1, 5, 10)
        k_req_cost, k_req_mst = find_mst(
            wg, method="kruskal", required_edges=[(1, 5)]
        )
        p_req_cost, p_req_mst = find_mst(
            wg, method="prim", start=3, required_edges=[(1, 5)]
        )
        assert k_req_cost == 16.0
        assert p_req_cost == 16.0
        assert (1, 5, 10) in k_req_mst
        assert (1, 5, 10) in p_req_mst

        # Cycle in required edges must return (None, [])
        assert find_mst(wg, "kruskal", required_edges=[(1, 2), (2, 3), (1, 3)]) == (
            None,
            [],
        )
        assert find_mst(
            wg, "prim", start=1, required_edges=[(1, 2), (2, 3), (1, 3)]
        ) == (None, [])
