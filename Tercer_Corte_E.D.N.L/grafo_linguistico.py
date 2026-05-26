# grafo_linguistico.py

import networkx as nx
import matplotlib.pyplot as plt

# =========================================
# GRAFO LINGÜÍSTICO
# =========================================

class GrafoLinguistico:

    def __init__(self):

        self.grafo = nx.Graph()

    # =========================================
    # AGREGAR RELACIÓN
    # =========================================

    def agregar_relacion(

        self,
        espanol,
        quechua,
        aymara,
        categoria

    ):

        self.grafo.add_node(espanol)
        self.grafo.add_node(quechua)
        self.grafo.add_node(aymara)
        self.grafo.add_node(categoria)

        self.grafo.add_edge(
            espanol,
            quechua
        )

        self.grafo.add_edge(
            espanol,
            aymara
        )

        self.grafo.add_edge(
            categoria,
            espanol
        )

    # =========================================
    # MOSTRAR GRAFO
    # =========================================

    def mostrar_grafo(self):

        plt.figure(figsize=(10, 7))

        nx.draw(

            self.grafo,

            with_labels=True,

            node_size=3000,

            font_size=9

        )

        plt.title(
            "AMAUTA - Grafo Lingüístico"
        )

        plt.show()