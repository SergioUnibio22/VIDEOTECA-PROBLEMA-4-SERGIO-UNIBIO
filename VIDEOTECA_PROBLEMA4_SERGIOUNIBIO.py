# Nombre del estudiante: Sergio Felipe Unibio Castillo
# Grupo: 213022B_2204
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación - 213022
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital

UMBRAL_CALIFICACION = 8
ANIO_LIMITE = 2015


def cumple_criterios(anio, calificacion, umbral, anio_limite):
    """Retorna True si el título cumple ambos criterios a la vez."""
    return calificacion >= umbral and anio >= anio_limite


def contar_titulos(catalogo, umbral, anio_limite):
    """Recorre la matriz y cuenta los títulos que cumplen ambos criterios."""
    contador = 0
    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]
        if cumple_criterios(anio, calificacion, umbral, anio_limite):
            contador += 1
    return contador


def mostrar_informe(catalogo, umbral, anio_limite):
    """Muestra el informe con los títulos que cumplen y el total."""
    print("=" * 45)
    print("        INFORME DE LA VIDEOTECA DIGITAL")
    print("=" * 45)
    print(f"Criterios: calificación >= {umbral} y año >= {anio_limite}")
    print("-" * 45)
    for titulo in catalogo:
        nombre, anio, calificacion, genero = titulo
        if cumple_criterios(anio, calificacion, umbral, anio_limite):
            print(f"- {nombre} ({anio}) | {calificacion} | {genero}")
    total = contar_titulos(catalogo, umbral, anio_limite)
    print("-" * 45)
    print(f"Total de títulos que cumplen ambos criterios: {total}")


def main():
    # Formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo = [
        ["Interestelar", 2014, 8.7, "Ciencia ficción"],
        ["Oppenheimer", 2023, 8.4, "Drama"],
        ["Avatar", 2009, 7.9, "Aventura"],
        ["Coco", 2017, 8.4, "Animación"],
        ["Cats", 2019, 3.4, "Musical"],
        ["Dune", 2021, 8.0, "Ciencia ficción"],
        ["Titanic", 1997, 7.9, "Romance"],
    ]
    mostrar_informe(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)


if __name__ == "__main__":
    main()
