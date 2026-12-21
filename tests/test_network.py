"""Unit tests for the network package (Network, max_flow, min_cut)."""

import pytest

from network import Network, max_flow, min_cut


class TestNetworkFlow:
    """Tests for Network initialization, Ford-Fulkerson, Edmonds-Karp, and Min-Cut."""

    def test_empty_network_and_validation(self) -> None:
        net = Network()
        assert net.is_empty is True
        assert max_flow(net, 0, 1) == 0.0
        assert min_cut(net, 0, 1) == []

        with pytest.raises(ValueError, match="non-negative"):
            Network([(0, 1, -5)])

    def test_clrs_classic_network(self) -> None:
        edges = [
            (0, 1, 16),
            (0, 2, 13),
            (1, 2, 10),
            (2, 1, 4),
            (1, 3, 12),
            (3, 2, 9),
            (2, 4, 14),
            (4, 3, 7),
            (3, 5, 20),
            (4, 5, 4),
        ]
        net = Network(edges)

        ff = max_flow(net, 0, 5, method="ford-fulkerson")
        ek = max_flow(net, 0, 5, method="edmonds-karp")
        cut = min_cut(net, 0, 5)

        assert ff == 23.0
        assert ek == 23.0
        assert sum(w for _, _, w in cut) == 23.0

    def test_reverse_residual_edge_and_string_labels(self) -> None:
        # Classic graph where sending flow S->A->B->T first requires canceling A->B
        edges = [
            ("S", "A", 1),
            ("S", "B", 1),
            ("A", "B", 1),
            ("A", "T", 1),
            ("B", "T", 1),
        ]
        net = Network(edges)

        assert max_flow(net, "S", "T", method="ford-fulkerson") == 2.0
        assert max_flow(net, "S", "T", method="edmonds-karp") == 2.0

        cut = min_cut(net, "S", "T")
        assert sum(w for _, _, w in cut) == 2.0
        assert max_flow(net, "S", "S") == 0.0
        assert min_cut(net, "S", "S") == []
