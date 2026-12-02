"""Problema 2 - Aplicacion de descuento para productos de un restaurante.

La categoria y el umbral son parametros configurables. Cambielos si el curso
o el grupo acordaron valores diferentes.
"""

CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 10_000  # COP; el descuento se activa si el precio es MAYOR.
TASA_DESCUENTO = 0.15

# Matriz: cada fila contiene [nombre del producto, categoria, precio base].
productos = [
    ["Jugo natural", "Bebidas", 12_000],
    ["Cafe", "Bebidas", 8_000],
    ["Hamburguesa", "Platos fuertes", 25_000],
    ["Limonada", "Bebidas", 15_000],
    ["Ensalada", "Entradas", 14_000],
    ["Agua", "Bebidas", 11_000],
]


def calcular_precio_final(categoria, precio_base):
    """Calcula el precio final aplicando 15 % si se cumplen las dos reglas."""
    if categoria.casefold() == CATEGORIA_OBJETIVO.casefold() and precio_base > UMBRAL_PRECIO:
        return round(precio_base * (1 - TASA_DESCUENTO))
    return precio_base


def mostrar_resultados(matriz_productos):
    """Muestra nombre, precio base y precio final de cada producto."""
    print("PRODUCTO              PRECIO BASE       PRECIO FINAL")
    print("-" * 57)

    for producto in matriz_productos:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre:<22} ${precio_base:>10,} COP  ${precio_final:>10,} COP")


if __name__ == "__main__":
    mostrar_resultados(productos)
