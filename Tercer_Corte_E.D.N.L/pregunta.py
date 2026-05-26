# pregunta.py

import random

# Clase que genera preguntas

class Pregunta:

    def __init__(self, palabra, palabras_nivel):

        # Palabra actual
        self.palabra = palabra

        # Lista de palabras del nivel
        self.palabras_nivel = palabras_nivel

    # Generar pregunta
    def generar_pregunta(self):

        # Respuesta correcta
        respuesta_correcta = (
            self.palabra.quechua
        )

        # Lista opciones
        opciones = [respuesta_correcta]

        # Generar respuestas incorrectas
        while len(opciones) < 4:

            palabra_random = random.choice(
                self.palabras_nivel
            )

            opcion = palabra_random.quechua

            # Evitar repetidas
            if opcion not in opciones:

                opciones.append(opcion)

        # Mezclar opciones
        random.shuffle(opciones)

        # Retornar pregunta
        return {

            "pregunta":
            f"¿Cómo se dice "
            f"'{self.palabra.espanol}' "
            f"en Quechua?",

            "respuesta":
            respuesta_correcta,

            "opciones":
            opciones
        }