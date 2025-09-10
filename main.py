import networkx as nx
from erdos_reyni_network import ErdosReyniNetwork
from utils import draw_graph
import matplotlib.pyplot as plt
import os

def main():
    N = 500
    average_degrees = [.8, 1, 8]

    networks = []

    for avg_deg in average_degrees:
        erdos_reyni_network = ErdosReyniNetwork(N, avg_degree=avg_deg)
        erdos_reyni_network.generate()
        networks.append(erdos_reyni_network)
    
    fig, axes = plt.subplots(1,3)
    fig.suptitle("Erdös-Réyni Networks")

    for i in range(len(average_degrees)):
        axes[i].set_title(f"Average Degree: {average_degrees[i]}")
        draw_graph(
            networks[i],
            nx.random_layout,
            node_color='skyblue',
            node_size=10,
            edge_color='gray',
            ax=axes[i]
        )
    
    plt.savefig(os.path.join(os.getcwd(), 'figs', 'generating_erdos_reyni_networks.png'))


if __name__ == "__main__":
    main()