# visualization.py
import networkx as nx
import matplotlib.pyplot as plt
from network_data import get_energy_network

def visualize_network():
    graph = get_energy_network()
    G = nx.DiGraph()

    for u in graph:
        for v, cap in graph[u].items():
            G.add_edge(u, v, capacity=cap)

    pos = nx.spring_layout(G, seed=42)
    edge_labels = nx.get_edge_attributes(G, 'capacity')

    nx.draw(G, pos, with_labels=True, node_color='lightgreen', node_size=2000, arrows=True)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Renewable Energy Transmission Network")
    plt.show()

if __name__ == "__main__":
    visualize_network()
