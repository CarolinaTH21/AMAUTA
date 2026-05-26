# nivel.py

# Clase que representa
# el nivel del jugador

class Nivel:

    def __init__(self):

        self.nivel_actual = 1

    # Subir nivel
    def subir_nivel(self):

        self.nivel_actual += 1