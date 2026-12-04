"""
Fase 5 - Evaluación Final POA
Estudiante: Freddy Leonardo Cortes Cobos - Grupo: 213022_985
Curso: Fundamentos de Programación (213022) - UNAD
Problema 2: Promoción en el menú de un restaurante
"""

# ---------------------------------------------------------------
# 1. CONSTANTES (reglas de la promoción)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Bebidas"   # categoría que recibe la promoción
UMBRAL_PRECIO = 10000            # el precio base debe ser MAYOR a este valor
DESCUENTO = 0.15                 # 15 %

# ---------------------------------------------------------------
# 2. MATRIZ DEL MENÚ: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Jugo natural",     "Bebidas",        8000],
    ["Limonada de coco", "Bebidas",       12000],
    ["Café especial",    "Bebidas",       15000],
    ["Bandeja paisa",    "Platos fuertes", 32000],
    ["Hamburguesa",      "Platos fuertes", 25000],
    ["Brownie",          "Postres",        9000],
    ["Tres leches",      "Postres",       11000],
    
]


# ---------------------------------------------------------------
# 3. MÓDULO (función): calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final de un producto.

    Aplica el descuento solo si se cumplen LAS DOS condiciones:
      - la categoría es la categoría objetivo, y
      - el precio base es mayor al umbral.
    En caso contrario, mantiene el precio base.
    """
    # strip() quita espacios sobrantes y lower() pasa a minúsculas,
    # así "Bebidas", "bebidas" y " BEBIDAS " se tratan igual.
    es_categoria_objetivo = categoria.strip().lower() == CATEGORIA_OBJETIVO.strip().lower()
    supera_umbral = precio_base > UMBRAL_PRECIO

    if es_categoria_objetivo and supera_umbral:
        return precio_base * (1 - DESCUENTO)
    return precio_base


# ---------------------------------------------------------------
# 4. SALIDA: informe con formato alineado
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    print("=" * 60)
    print("PROMOCIÓN DEL MENÚ")
    print(f"Categoría objetivo: {CATEGORIA_OBJETIVO} | "
          f"Umbral: > ${UMBRAL_PRECIO:,.0f} | Descuento: {DESCUENTO * 100:.0f} %")
    print("=" * 60)
    print(f"{'Producto':<20}{'Precio base':>18}{'Precio final':>18}")
    print("-" * 60)

    for producto in matriz:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        print(f"{nombre:<20}{'$' + format(precio_base, ',.2f'):>18}"
              f"{'$' + format(precio_final, ',.2f'):>18}")

    print("=" * 60)


if __name__ == "__main__":
    mostrar_informe(menu)
