# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5: Evaluación Final POA - Problema 2 (Menú de restaurante)
# Estudiante: Carlos Felipe Pinto Landinez
# ==============================================================================


def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto.
    Aplica un 15 % de descuento solo si el producto pertenece a la
    categoria_objetivo y su precio_base es mayor que umbral_precio.
    """
    porcentaje_descuento = 0.15

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - porcentaje_descuento)
    else:
        precio_final = precio_base

    return precio_final


def mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú y muestra el nombre del producto,
    su precio base y su precio final.
    """
    print("=" * 72)
    print("REPORTE DE PRECIOS - MENÚ DEL RESTAURANTE")
    print(f"Promoción: 15% de descuento en '{categoria_objetivo}' con precio base > {umbral_precio}")
    print("=" * 72)
    print(f"{'Producto':<24} {'Precio Base':>14} {'Precio Final':>15} {'Promoción':>16}")
    print("-" * 72)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio
        )

        if precio_final < precio_base:
            estado_promo = "15% aplicado"
        else:
            estado_promo = "Sin descuento"

        print(f"{nombre:<24} ${precio_base:>13,.0f} ${precio_final:>14,.0f} {estado_promo:>16}")

    print("=" * 72)


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Sopa de verduras", "Entradas", 12000],
        ["Ajiaco santafereño", "Entradas", 22000],
        ["Bandeja paisa", "Platos fuertes", 34000],
        ["Pechuga a la plancha", "Platos fuertes", 26000],
        ["Mojarra frita", "Platos fuertes", 24000],
        ["Jugo natural", "Bebidas", 7000],
        ["Limonada natural", "Bebidas", 6500],
        ["Postre de chocolate", "Postres", 11000],
    ]

    categoria_objetivo = "Platos fuertes"
    umbral_precio = 25000

    mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()