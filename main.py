import networkx as nx
from erdos_reyni_network import ErdosReyniNetwork
from uniform_anexation import UniformAnexation
from preferential_anexation import PreferentialAnexation
from utils import draw_graph
import matplotlib.pyplot as plt
import os


def main():
    graph = ErdosReyniNetwork(4, p=1)
    graph.generate()

    new_graph = PreferentialAnexation(graph, 1000, 4)
    new_graph.run()

    draw_graph(
        new_graph,
        nx.random_layout,
        node_color='skyblue',
        node_size=10,
        edge_color='gray',
    )

    plt.show()

    new_graph.distribution()

    plt.show()


if __name__ == "__main__":
    main()