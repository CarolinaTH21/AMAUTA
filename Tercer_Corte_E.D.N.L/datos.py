# datos.py

from palabra import Palabra
from categoria import Categoria

# =========================================
# CATEGORÍA: ANIMALES
# NIVEL 1
# =========================================

animales = Categoria("Animales")

animales.agregar_palabra(
    Palabra("Perro", "Allqu", "Anu", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Gato", "Misi", "Phisi", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Pájaro", "Pisqu", "Jamach'i", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Vaca", "Waka", "Waka", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Llama", "Llama", "Qawra", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Caballo", "Kawallu", "Kawallu", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Pez", "Challwa", "Challwa", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Gallina", "Wallpa", "Wallpa", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Cerdo", "Khuchi", "Khuchi", 1, "Animales")
)

animales.agregar_palabra(
    Palabra("Oveja", "Uwija", "Uwija", 1, "Animales")
)

# =========================================
# CATEGORÍA: NATURALEZA
# NIVEL 2
# =========================================

naturaleza = Categoria("Naturaleza")

naturaleza.agregar_palabra(
    Palabra("Agua", "Yaku", "Uma", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Sol", "Inti", "Inti", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Luna", "Killa", "Phaxsi", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Montaña", "Orqo", "Qullu", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Fuego", "Nina", "Nina", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Tierra", "Allpa", "Uraqi", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Río", "Mayu", "Jawira", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Viento", "Wayra", "Thaya", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Árbol", "Sach'a", "Koka", 2, "Naturaleza")
)

naturaleza.agregar_palabra(
    Palabra("Lluvia", "Para", "Jallu", 2, "Naturaleza")
)

# =========================================
# CATEGORÍA: FAMILIA
# NIVEL 3
# =========================================

familia = Categoria("Familia")

familia.agregar_palabra(
    Palabra("Madre", "Mama", "Tayka", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Padre", "Tayta", "Awki", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Hermano", "Wawqi", "Jilata", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Hermana", "Ñaña", "Kullaka", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Hijo", "Churi", "Yuqa", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Hija", "Ususi", "Phuchha", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Abuelo", "Machu", "Achachi", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Abuela", "Paya", "Awicha", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Bebé", "Wawa", "Wawa", 3, "Familia")
)

familia.agregar_palabra(
    Palabra("Familia", "Ayllu", "Ayllu", 3, "Familia")
)

# =========================================
# CATEGORÍA: COMIDA
# NIVEL 4
# =========================================

comida = Categoria("Comida")

comida.agregar_palabra(
    Palabra("Papa", "Papa", "Ch'uqi", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Maíz", "Sara", "Tunqu", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Carne", "Aycha", "Aycha", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Pan", "Tanta", "Tant'a", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Leche", "Ñuñu", "Lichi", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Queso", "Kisu", "Kisu", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Sopa", "Lawa", "Wallaqi", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Sal", "Kachi", "Jayu", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Ají", "Uchu", "Wayk'a", 4, "Comida")
)

comida.agregar_palabra(
    Palabra("Fruta", "Ruru", "Achu", 4, "Comida")
)

# =========================================
# CATEGORÍA: CUERPO HUMANO
# NIVEL 5
# =========================================

cuerpo = Categoria("Cuerpo Humano")

cuerpo.agregar_palabra(
    Palabra("Cabeza", "Uma", "P'iqi", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Ojo", "Ñawi", "Nayra", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Boca", "Simi", "Laka", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Mano", "Maki", "Ampara", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Pie", "Chaki", "Kayu", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Nariz", "Sinqa", "Qhana", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Oreja", "Rinri", "Jinchu", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Corazón", "Sunqu", "Chuymani", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Brazo", "Makilla", "Ampar", 5, "Cuerpo Humano")
)

cuerpo.agregar_palabra(
    Palabra("Pierna", "Chank", "Qullu", 5, "Cuerpo Humano")
)

# =========================================
# LISTA GENERAL
# =========================================

categorias = [

    animales,
    naturaleza,
    familia,
    comida,
    cuerpo

]