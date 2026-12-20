from graph import Graph
from utils.path import find_path

if __name__ == "__main__":
    SAMPLE_ADJ_LIST = {1: [2, 3], 2: [], 3: [4, 5], 4: [], 5: []}
    g = Graph(SAMPLE_ADJ_LIST)

    _, path = find_path(g, 1, 5, "bfs")
    print(path)
