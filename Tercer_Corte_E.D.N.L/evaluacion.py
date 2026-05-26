# evaluacion.py

import random

# =========================================
# CLASE EVALUACION
# =========================================

class Evaluacion:

    def __init__(

        self,
        palabra,
        palabras_categoria

    ):

        self.palabra = palabra
        self.palabras_categoria = palabras_categoria

    # =====================================
    # GENERAR EVALUACION
    # =====================================

    def generar_evaluacion(self):

        # Si ambas palabras son iguales
        if (

            self.palabra.quechua.lower()
            ==
            self.palabra.aymara.lower()

        ):

            tipos = [

                self.identificar_ambos,
                self.completar_frase

            ]

        else:

            tipos = [

                self.pregunta_quechua,
                self.pregunta_aymara,
                self.identificar_idioma,
                self.completar_frase

            ]

        return random.choice(
            tipos
        )()

    # =====================================
    # GENERAR OPCIONES
    # =====================================

    def generar_opciones(

        self,
        atributo,
        correcta

    ):

        opciones = [correcta]

        usadas = set(opciones)

        while len(opciones) < 4:

            palabra_random = random.choice(
                self.palabras_categoria
            )

            opcion = getattr(
                palabra_random,
                atributo
            )

            if (

                opcion not in usadas

                and

                opcion != correcta

            ):

                opciones.append(opcion)
                usadas.add(opcion)

        random.shuffle(opciones)

        return opciones

    # =====================================
    # QUECHUA
    # =====================================

    def pregunta_quechua(self):

        correcta = self.palabra.quechua

        return {

            "tipo": "opciones",

            "pregunta":
            f"¿Cómo se dice:\n\n"
            f"{self.palabra.espanol}\n\n"
            f"en Quechua?",

            "respuesta":
            correcta,

            "opciones":
            self.generar_opciones(
                "quechua",
                correcta
            )
        }

    # =====================================
    # AYMARA
    # =====================================

    def pregunta_aymara(self):

        correcta = self.palabra.aymara

        return {

            "tipo": "opciones",

            "pregunta":
            f"¿Cómo se dice:\n\n"
            f"{self.palabra.espanol}\n\n"
            f"en Aymara?",

            "respuesta":
            correcta,

            "opciones":
            self.generar_opciones(
                "aymara",
                correcta
            )
        }

    # =====================================
    # IDENTIFICAR IDIOMA
    # =====================================

    def identificar_idioma(self):

        usar_quechua = random.choice(
            [True, False]
        )

        if usar_quechua:

            palabra = self.palabra.quechua
            correcta = "Quechua"

        else:

            palabra = self.palabra.aymara
            correcta = "Aymara"

        return {

            "tipo": "opciones",

            "pregunta":
            f"La palabra:\n\n"
            f"{palabra}\n\n"
            f"significa:\n"
            f"{self.palabra.espanol}\n\n"
            f"¿A qué idioma pertenece?",

            "respuesta":
            correcta,

            "opciones":
            [
                "Quechua",
                "Aymara"
            ]
        }

    # =====================================
    # IDENTIFICAR AMBOS
    # =====================================

    def identificar_ambos(self):

        return {

            "tipo": "opciones",

            "pregunta":
            f"La palabra:\n\n"
            f"{self.palabra.quechua}\n\n"
            f"significa:\n"
            f"{self.palabra.espanol}\n\n"
            f"¿A qué idioma pertenece?",

            "respuesta":
            "Ambos",

            "opciones":
            [
                "Quechua",
                "Aymara",
                "Ambos"
            ]
        }

    # =====================================
    # COMPLETAR FRASE
    # =====================================

    def completar_frase(self):

        idioma = random.choice(
            ["Quechua", "Aymara"]
        )

        if idioma == "Quechua":

            correcta = self.palabra.quechua

        else:

            correcta = self.palabra.aymara

        return {

            "tipo": "texto",

            "pregunta":
            f"Completa:\n\n"
            f"La palabra "
            f"'{self.palabra.espanol}' "
            f"en {idioma} es:",

            "respuesta":
            correcta
        }