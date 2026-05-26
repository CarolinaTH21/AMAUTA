# interfaz.py

import tkinter as tk
from tkinter import messagebox
import random

from datos import categorias
from usuario import Usuario
from evaluacion import Evaluacion
from leccion import Leccion

# =========================================
# CLASE INTERFAZ
# =========================================

class Interfaz:

    def __init__(self):

        # =====================================
        # USUARIO
        # =====================================

        self.usuario = Usuario(
            "Jugador"
        )

        # =====================================
        # VARIABLES
        # =====================================

        self.correctas = 0
        self.incorrectas = 0

        self.usadas = []

        self.categoria_actual = None

        self.evaluacion_actual = None

        # =====================================
        # VENTANA
        # =====================================

        self.ventana = tk.Tk()

        self.ventana.title(
            "AMAUTA"
        )

        self.ventana.geometry(
            "1000x700"
        )

        self.ventana.configure(
            bg="#58CC02"
        )

        # =====================================
        # TITULO
        # =====================================

        titulo = tk.Label(

            self.ventana,

            text="AMAUTA",

            font=("Arial", 30, "bold"),

            bg="#58CC02",

            fg="white"

        )

        titulo.pack(pady=15)

        # =====================================
        # INFO USUARIO
        # =====================================

        self.info = tk.Label(

            self.ventana,

            text=self.info_usuario(),

            font=("Arial", 14, "bold"),

            bg="#58CC02",

            fg="white"

        )

        self.info.pack()

        # =====================================
        # FRAME PRINCIPAL
        # =====================================

        self.frame = tk.Frame(

            self.ventana,

            bg="white",

            bd=4,

            relief="solid"

        )

        self.frame.pack(

            padx=20,
            pady=20,

            fill="both",
            expand=True

        )

        # =====================================
        # LABEL CATEGORIA
        # =====================================

        self.label_categoria = tk.Label(

            self.frame,

            text="",

            font=("Arial", 16, "bold"),

            bg="white",

            fg="#555"

        )

        self.label_categoria.pack(
            pady=10
        )

        # =====================================
        # LABEL PRINCIPAL
        # =====================================

        self.label = tk.Label(

            self.frame,

            text="",

            font=("Arial", 18),

            bg="white",

            justify="center",

            wraplength=800

        )

        self.label.pack(
            pady=20
        )

        # =====================================
        # BOTONES OPCIONES
        # =====================================

        self.botones = []

        for i in range(4):

            boton = tk.Button(

                self.frame,

                text="",

                width=30,

                height=2,

                font=("Arial", 12),

                bg="#EAEAEA"

            )

            self.botones.append(
                boton
            )

        # =====================================
        # ENTRY
        # =====================================

        self.entrada = tk.Entry(

            self.frame,

            font=("Arial", 16),

            width=30

        )

        # =====================================
        # BOTON COMPROBAR
        # =====================================

        self.boton_comprobar = tk.Button(

            self.frame,

            text="COMPROBAR",

            font=("Arial", 12, "bold"),

            bg="#58CC02",

            fg="white",

            command=self.comprobar

        )

        # =====================================
        # BOTON CONTINUAR
        # =====================================

        self.boton_continuar = tk.Button(

            self.frame,

            text="CONTINUAR",

            font=("Arial", 12, "bold"),

            bg="#1CB0F6",

            fg="white"

        )

        # =====================================
        # BOTON SALIR
        # =====================================

        self.boton_salir = tk.Button(

            self.ventana,

            text="FINALIZAR",

            font=("Arial", 12, "bold"),

            bg="#FF4B4B",

            fg="white",

            command=self.finalizar

        )

        self.boton_salir.pack(
            pady=10
        )

        # =====================================
        # MOSTRAR CATEGORIAS
        # =====================================

        self.mostrar_categorias()

        self.ventana.mainloop()

    # =====================================
    # INFO USUARIO
    # =====================================

    def info_usuario(self):

        return (
            f"Puntos: {self.usuario.puntos}"
        )

    # =====================================
    # LIMPIAR INTERFAZ
    # =====================================

    def limpiar(self):

        # BOTONES
        for boton in self.botones:

            boton.pack_forget()

            boton.config(
                state=tk.NORMAL
            )

        # ENTRY
        self.entrada.pack_forget()

        self.entrada.config(
            state=tk.NORMAL
        )

        self.entrada.delete(
            0,
            tk.END
        )

        # BOTON COMPROBAR
        self.boton_comprobar.pack_forget()

        self.boton_comprobar.config(
            state=tk.NORMAL
        )

        # BOTON CONTINUAR
        self.boton_continuar.pack_forget()

        self.boton_continuar.config(
            state=tk.NORMAL
        )

    # =====================================
    # MOSTRAR CATEGORIAS
    # =====================================

    def mostrar_categorias(self):

        self.limpiar()

        self.label_categoria.config(
            text="SELECCIONA UNA CATEGORIA"
        )

        self.label.config(

            text=
            "Escoge la categoría "
            "que deseas practicar."

        )

        for i, categoria in enumerate(categorias):

            if i < 4:

                self.botones[i].config(

                    text=categoria.nombre,

                    command=lambda c=categoria:
                    self.seleccionar_categoria(c)

                )

                self.botones[i].pack(
                    pady=10
                )

    # =====================================
    # SELECCIONAR CATEGORIA
    # =====================================

    def seleccionar_categoria(self, categoria):

        self.categoria_actual = categoria

        self.correctas = 0
        self.incorrectas = 0

        self.usadas = []

        self.generar_leccion()

    # =====================================
    # GENERAR LECCION
    # =====================================

    def generar_leccion(self):

        self.limpiar()

        disponibles = [

            palabra

            for palabra in
            self.categoria_actual.palabras

            if palabra.espanol
            not in self.usadas

        ]

        # TERMINAR CATEGORIA
        if len(disponibles) == 0:

            self.resumen_categoria()
            return

        # ELEGIR PALABRA
        palabra = random.choice(
            disponibles
        )

        self.usadas.append(
            palabra.espanol
        )

        # MOSTRAR CATEGORIA
        self.label_categoria.config(

            text=
            f"Categoria: "
            f"{self.categoria_actual.nombre}"

        )

        # CREAR LECCION
        leccion = Leccion(
            palabra
        )

        self.label.config(

            text=
            leccion.generar_leccion()

        )

        # CREAR EVALUACION
        evaluacion = Evaluacion(

            palabra,
            self.categoria_actual.palabras

        )

        self.evaluacion_actual = (
            evaluacion.generar_evaluacion()
        )

        # BOTON COMENZAR
        self.boton_continuar.config(

            text="COMENZAR",

            command=self.mostrar_evaluacion

        )

        self.boton_continuar.pack(
            pady=20
        )

    # =====================================
    # MOSTRAR EVALUACION
    # =====================================

    def mostrar_evaluacion(self):

        self.limpiar()

        evaluacion = self.evaluacion_actual

        self.label.config(

            text=
            evaluacion["pregunta"]

        )

        # =====================================
        # OPCIONES
        # =====================================

        if evaluacion["tipo"] == "opciones":

            for i, opcion in enumerate(
                evaluacion["opciones"]
            ):

                self.botones[i].config(

                    text=opcion,

                    state=tk.NORMAL,

                    command=lambda x=i:
                    self.verificar_opcion(x)

                )

                self.botones[i].pack(
                    pady=5
                )

        # =====================================
        # TEXTO
        # =====================================

        elif evaluacion["tipo"] == "texto":

            # ACTIVAR ENTRY
            self.entrada.config(
                state=tk.NORMAL
            )

            # BORRAR RESPUESTA ANTERIOR
            self.entrada.delete(
                0,
                tk.END
            )

            self.entrada.pack(
                pady=20
            )

            # ACTIVAR BOTON
            self.boton_comprobar.config(
                state=tk.NORMAL
            )

            self.boton_comprobar.pack(
                pady=10
            )

    # =====================================
    # VERIFICAR OPCION
    # =====================================

    def verificar_opcion(self, indice):

        seleccion = self.botones[
            indice
        ]["text"]

        correcta = self.evaluacion_actual[
            "respuesta"
        ]

        # DESHABILITAR BOTONES
        for boton in self.botones:

            boton.config(
                state=tk.DISABLED
            )

        # RESPUESTA CORRECTA
        if seleccion == correcta:

            self.correcto()

        # RESPUESTA INCORRECTA
        else:

            self.incorrecto(correcta)

    # =====================================
    # COMPROBAR TEXTO
    # =====================================

    def comprobar(self):

        respuesta = self.entrada.get().strip()

        correcta = self.evaluacion_actual[
            "respuesta"
        ]

        # DESHABILITAR
        self.entrada.config(
            state=tk.DISABLED
        )

        self.boton_comprobar.config(
            state=tk.DISABLED
        )

        # CORRECTA
        if (

            respuesta.lower()
            ==
            correcta.lower()

        ):

            self.correcto()

        # INCORRECTA
        else:

            self.incorrecto(correcta)

    # =====================================
    # RESPUESTA CORRECTA
    # =====================================

    def correcto(self):

        self.correctas += 1

        # SUMAR PUNTOS
        self.usuario.sumar_puntos(10)

        # ACTUALIZAR LABEL
        self.info.config(

            text=self.info_usuario()

        )

        # MENSAJE
        messagebox.showinfo(

            "Correcto",

            "¡Respuesta correcta!"

        )

        # CONTINUAR
        self.boton_continuar.config(

            text="SIGUIENTE",

            command=self.generar_leccion

        )

        self.boton_continuar.pack(
            pady=20
        )

    # =====================================
    # RESPUESTA INCORRECTA
    # =====================================

    def incorrecto(self, correcta):

        self.incorrectas += 1

        messagebox.showerror(

            "Incorrecto",

            f"La respuesta correcta era:\n"
            f"{correcta}"

        )

        # DESHABILITAR
        for boton in self.botones:

            boton.config(
                state=tk.DISABLED
            )

        self.entrada.config(
            state=tk.DISABLED
        )

        self.boton_comprobar.config(
            state=tk.DISABLED
        )

        # MOSTRAR SIGUIENTE
        self.boton_continuar.config(

            text="SIGUIENTE",

            command=self.generar_leccion

        )

        self.boton_continuar.pack(
            pady=20
        )

    # =====================================
    # RESUMEN
    # =====================================

    def resumen_categoria(self):

        resumen = (

            f"CATEGORIA FINALIZADA\n\n"

            f"Categoria:\n"
            f"{self.categoria_actual.nombre}\n\n"

            f"Correctas:\n"
            f"{self.correctas}\n\n"

            f"Incorrectas:\n"
            f"{self.incorrectas}\n\n"

            f"Puntos Totales:\n"
            f"{self.usuario.puntos}"

        )

        messagebox.showinfo(

            "Resumen",

            resumen

        )

        # VOLVER A CATEGORIAS
        self.mostrar_categorias()

    # =====================================
    # FINALIZAR
    # =====================================

    def finalizar(self):

        self.ventana.destroy()