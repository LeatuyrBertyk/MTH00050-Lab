"""Demo entry point for the flow network module."""

from network.network import Network
from network.utils.max_flow_min_cut import max_flow, min_cut


def main() -> None:
    """Run sample demonstrations of max-flow and min-cut algorithms."""
    edge_list = [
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
    source, sink = 0, 5
    net = Network(edge_list)

    print("\n===== [Max-Flow & Min-Cut] =====")
    ff_flow = max_flow(net, source, sink, method="ford-fulkerson")
    ek_flow = max_flow(net, source, sink, method="edmonds-karp")
    cut_edges = min_cut(net, source, sink)

    print(f"Max-flow (Ford-Fulkerson): {ff_flow}")
    print(f"Max-flow (Edmonds-Karp):   {ek_flow}")
    print(f"Min-cut edges:             {cut_edges}")
    print(f"Min-cut total capacity:    {sum(w for _, _, w in cut_edges)}")


if __name__ == "__main__":
    main()
