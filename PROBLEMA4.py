# PROBLEMA 4: VIDEOTECA DIGITAL
# Fase 5 - Fundamentos de Programacion
# UNAD - Grupo 213022_184

# Matriz con informacion de siete peliculas
# [Titulo, Año, Calificacion, Genero]

videoteca = [
    ["Inception", 2010, 8.8, "Ciencia ficcion"],
    ["Interstellar", 2014, 8.7, "Ciencia ficcion"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Spider-Man: Cruzando el multiverso", 2023, 8.6, "Animacion"],
    ["The Batman", 2022, 7.8, "Accion"],
    ["Intensamente 2", 2024, 7.6, "Animacion"]
]

# Criterios de popularidad y actualidad
calificacion_minima = 8.0
anio_limite = 2020


# Funcion para contar los titulos que cumplen
# simultaneamente ambos criterios

def contar_titulos(matriz, calificacion, anio):

    contador = 0

    for pelicula in matriz:

        if pelicula[2] >= calificacion and pelicula[1] >= anio:
            contador += 1

    return contador


# Llamada a la funcion
total = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)


# Presentacion de resultados
print("========================================")
print(" SISTEMA DE EVALUACION DE VIDEOTECA")
print("========================================")

print("Calificacion minima:", calificacion_minima)
print("Año limite:", anio_limite)

print("----------------------------------------")
print("TOTAL DE TITULOS QUE CUMPLEN:")
print(total)
print("========================================")