# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital
# Objetivo: contar cuántos títulos son buenos (calificación alta) Y recientes (año nuevo)

# 1. Los datos: cada fila es una película con este orden:
#    [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Parásitos", 2019, 8.5, "Suspenso"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Toy Story", 1995, 8.3, "Animación"],
    ["Avatar", 2009, 7.8, "Ciencia ficción"],
    ["Joker", 2019, 8.4, "Drama"],
]

# 2. Las reglas que yo defino para decidir qué películas cuentan
CALIFICACION_MINIMA = 8.0   # la peli debe tener 8.0 o más
ANIO_LIMITE = 2015          # la peli debe ser del 2015 en adelante


# 3. La función: recorre el catálogo y cuenta las pelis que cumplen las dos reglas
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0  # empieza en cero, como cuando uno apenas va a empezar a contar

    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]

        # Tiene que cumplir las dos cosas al mismo tiempo
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador = contador + 1

    return contador


# 4. Programa principal
print("=== VIDEOTECA DIGITAL ===")
print("Catálogo completo:")
for fila in catalogo:
    print(f"- {fila[0]} | Año: {fila[1]} | Calificación: {fila[2]} | Género: {fila[3]}")

print()
print(f"Buscando películas con calificación de {CALIFICACION_MINIMA} o más")
print(f"y lanzadas desde el año {ANIO_LIMITE} en adelante...")

total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_LIMITE)

print()
print(f"Total de títulos que cumplen las dos condiciones: {total}")
