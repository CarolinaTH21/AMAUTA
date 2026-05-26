# usuario.py

# =========================================
# CLASE USUARIO
# =========================================

class Usuario:

    def __init__(

        self,
        nombre

    ):

        self.nombre = nombre

        # Puntos acumulados
        self.puntos = 0

    # =====================================
    # SUMAR PUNTOS
    # =====================================

    def sumar_puntos(

        self,
        cantidad

    ):

        self.puntos += cantidad