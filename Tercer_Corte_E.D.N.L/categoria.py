# categoria.py

# =========================================
# CLASE CATEGORIA
# Agrupa palabras
# =========================================

class Categoria:

    def __init__(self, nombre):

        self.nombre = nombre
        self.palabras = []

    # Agregar palabra
    def agregar_palabra(self, palabra):

        self.palabras.append(
            palabra
        )