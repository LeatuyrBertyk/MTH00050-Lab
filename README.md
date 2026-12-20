# Combinatorial Mathematics

> Python code implementation and sample tests for Graph, Tree and Network data structure, prepare for the Final test of MTH00050-Combinatorial Mathematics course at HCMUS.

> [!NOTE]
> **Disclaimer:** This repository and its materials are intended for educational and research purposes only.

---

## Project structure

```text
MTH00050-Lab/
├── graph/
│   ├── utils/
│   │   ├── minimum_spanning_tree.py  # Prim & Kruskal MST algorithms
│   │   └── path.py                   # Traversal & shortest path algorithms
│   ├── graph.py                      # Un-weighted graph implementation
│   ├── main.py                       # Entry point for graph module
│   └── weight_graph.py               # Weighted graph implementation
├── network/
│   ├── utils/
│   │   └── max_flow.py               # Max-flow algorithms
│   ├── main.py                       # Entry point for network module
│   └── network.py                    # Flow network implementation
├── tree/
│   ├── utils/
│   │   └── build_tree.py             # Binary tree reconstruction utilities
│   ├── main.py                       # Entry point for tree module
│   └── tree.py                       # Tree / BST implementation
├── .gitignore
└── README.md
```

## Getting started

Clone the repository:

```bash
git clone https://github.com/LeatuyrBertyk/MTH00050-Lab
cd MTH00050-Lab
```

Then set up an environment with **one** of the following:

<details open>
<summary><b>Conda</b></summary>

```bash
conda env create -f environment.yml
conda activate mth00050-lab
```

</details>

<details>
<summary><b>pip / venv</b></summary>

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # or `pip install -e ".[dev]"` for development
```

</details>

## Usage

Run the experiment with default settings:

### Graph demo

```bash
python -m graph.main
```

### Tree demo

```bash
python -m tree.main
```

### Network demo

```bash
python -m network.main
```
