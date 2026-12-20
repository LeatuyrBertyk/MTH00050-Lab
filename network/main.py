from network.network import Network
from network.utils.max_flow_min_cut import max_flow, min_cut

if __name__ == "__main__":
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
    network = Network(edge_list)

    print(f"Max-flow: {max_flow(network, source, sink)}")
    print(f"Min-cut: {min_cut(network, source, sink)}")
