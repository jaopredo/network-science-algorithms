import networkx as nx
import numpy as np
import matplotlib.pyplot as plt


class UniformAnexation(nx.Graph):
    def __init__(self, initial_network: nx.Graph, n: int, k: int, **attr):
        """Graph with uniform annexation built_in

        Args:
            initial_network (nx.Graph): The initial network
            n (int): How many nodes will be added
        """
        super().__init__(**attr)

        self.add_edges_from(initial_network.edges())

        self.n = n
        self.k = k
    
    def run(self):
        """Method that starts the uniform annexation
        """
        N = self.number_of_nodes()
    
        for i in range(N, N+self.n):
            choices = np.random.choice(self.nodes(), self.k)
            links = [
                (i, j) for j in choices
            ]

            self.add_edges_from(links)
    
    def distribution(self):
        """Plots the degree's distribuition
        """

        degrees = [ deg for v, deg in self.degree() ]

        plt.hist(degrees, range(min(degrees), max(degrees)), density=True, color='skyblue')

        plt.xlabel("Grau")
        plt.ylabel("Fração de nós")
        plt.title("Distribuição dos Nós")
