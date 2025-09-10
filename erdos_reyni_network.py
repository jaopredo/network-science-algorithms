import networkx as nx
import numpy as np


class ErdosReyniNetwork(nx.Graph):
    def __init__(self, n: int, incoming_graph_data=None, **attr):
        super().__init__(incoming_graph_data, **attr)
        
        self.p = None
        self.avg_degree = None
        self.n = n

        if 'p' in attr:  # Checks if I passed the probability of each link
            self.p = attr['p']
            self.avg_degree = (n-1)*self.p
        elif 'avg_degree' in attr:  # Checks if I passed the average degree of the network
            self.avg_degree = attr['avg_degree']
            self.p = self.avg_degree / (self.n-1)

    def populate(self):
        """Method for populating the nodes' internal structure
        """
        for i in range(self.n):
            self.add_node(i)
    
    def generate(self):
        """Method for generating the random links
        """
        nodes_list = self.nodes()

        if len(nodes_list) == 0:
            self.populate()
        
        nodes_list = self.nodes()

        n = len(nodes_list)

        for i in range(n):
            for j in range(i+1,n):
                create_link_between = np.random.random() <= self.p
                if create_link_between:
                    self.add_edge(i, j)
