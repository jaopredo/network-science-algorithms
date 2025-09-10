import networkx as nx
import matplotlib.pyplot as plt

def draw_graph(G, layout = None, **kwargs):
    pos = nx.spring_layout(G)
    
    if layout:
        pos = layout(G)

    # Desenhar o grafo
    nx.draw(G, pos, **kwargs)
