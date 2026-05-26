# leccion.py

import random

# =========================================
# CLASE LECCION
# =========================================

class Leccion:

    def __init__(self, palabra):

        self.palabra = palabra

    # =====================================
    # GENERAR LECCIÓN
    # =====================================

    def generar_leccion(self):

        # =================================
        # SI SON IGUALES
        # =================================

        if (

            self.palabra.quechua.lower()
            ==
            self.palabra.aymara.lower()

        ):

            mensajes = [

                (
                    f"CATEGORÍA: "
                    f"{self.palabra.categoria}\n\n"

                    f"La palabra en español:\n"
                    f"{self.palabra.espanol}\n\n"

                    f"se escribe igual en:\n\n"

                    f"Quechua:\n"
                    f"{self.palabra.quechua}\n\n"

                    f"Aymara:\n"
                    f"{self.palabra.aymara}"
                ),

                (
                    f"COMPARACIÓN LINGÜÍSTICA\n\n"

                    f"Español:\n"
                    f"{self.palabra.espanol}\n\n"

                    f"Quechua y Aymara "
                    f"usan la misma palabra:\n\n"

                    f"{self.palabra.quechua}"
                )

            ]

        # =================================
        # SI SON DIFERENTES
        # =================================

        else:

            mensajes = [

                (
                    f"CATEGORÍA: "
                    f"{self.palabra.categoria}\n\n"

                    f"Español:\n"
                    f"{self.palabra.espanol}\n\n"

                    f"Quechua:\n"
                    f"{self.palabra.quechua}\n\n"

                    f"Aymara:\n"
                    f"{self.palabra.aymara}"
                ),

                (
                    f"COMPARACIÓN LINGÜÍSTICA\n\n"

                    f"Significado:\n"
                    f"{self.palabra.espanol}\n\n"

                    f"En Quechua:\n"
                    f"{self.palabra.quechua}\n\n"

                    f"En Aymara:\n"
                    f"{self.palabra.aymara}"
                )

            ]

        return random.choice(
            mensajes
        )