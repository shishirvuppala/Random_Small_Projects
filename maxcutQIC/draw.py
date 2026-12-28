import networkx as nx
import matplotlib.pyplot as plt
from adiabatic import load_graph

def draw_graph(filepath, one_indexed=True, save_path=None):
    n, edges = load_graph(filepath, one_indexed)
    offset = 1 if one_indexed else 0

    G = nx.Graph()
    G.add_nodes_from(range(n))
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=42)
    labels = {i: str(i + offset) for i in range(n)}
    edge_labels = {(u, v): f"{w:g}" for u, v, w in edges}

    plt.figure(figsize=(6, 5))
    nx.draw(
        G, pos,
        labels=labels,
        node_color="#4C78A8",
        node_size=700,
        font_color="white",
        font_weight="bold",
        edge_color="#555555",
        width=2,
    )
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9)
    plt.axis("off")
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300)
    plt.show()


if __name__ == "__main__":
    draw_graph("graphs/graph3.txt", save_path="grap.png")