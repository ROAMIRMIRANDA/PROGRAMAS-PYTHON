

# Nombre:           Roamir Miranda Carrillo
# Grupo:            213022_154
# Programa:         Ingenieria Electronica
# Codigo Fuente:    Autoria Propia


# ============================================================
# GESTIÓN DE PRECIOS CON PROMOCIÓN - MENÚ DE RESTAURANTE
# Sistema de facturación para múltiples clientes (máx. 10)
# ============================================================

# --- Parámetros de la promoción ---
CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL_PRECIO      = 20000   # Precio base mínimo para aplicar descuento
DESCUENTO          = 0.15
MAX_CLIENTES       = 10

# --- Matriz del menú [Nombre, Categoría, Precio Base] ---
menu = [
    [1, "Bandeja Paisa",       "Plato Fuerte", 32000],
    [2, "Sancocho de Gallina", "Plato Fuerte", 25000],
    [3, "Arroz con Pollo",     "Plato Fuerte", 18000],
    [4, "Jugo de Mango",       "Bebida",        8000],
    [5, "Limonada de Coco",    "Bebida",       12000],
    [6, "Flan de Caramelo",    "Postre",        9500],
    [7, "Brownie con Helado",  "Postre",       22000],
]

# -------------------------------------------------------
# MÓDULO: Mostrar el menú disponible
# -------------------------------------------------------
def mostrar_menu():
    print("\n" + "=" * 58)
    print("         MENÚ DEL RESTAURANTE")
    print("=" * 58)
    print(f"  {'#':<4} {'Producto':<22} {'Categoría':<15} {'Precio':>8}")
    print("-" * 58)
    for item in menu:
        num, nombre, categoria, precio = item
        print(f"  {num:<4} {nombre:<22} {categoria:<15} ${precio:>7,}")
    print("=" * 58)

# -------------------------------------------------------
# MÓDULO: Calcular precio final con lógica de promoción
# -------------------------------------------------------
def calcular_precio_final(producto):
    """
    Aplica 15% de descuento si:
      - La categoría es la objetivo, Y
      - El precio base supera el umbral definido.
    De lo contrario mantiene el precio base.
    """
    _, nombre, categoria, precio_base = producto

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base * (1 - DESCUENTO)
        aplica_promo = True
    else:
        precio_final = precio_base
        aplica_promo = False

    return precio_final, aplica_promo

# -------------------------------------------------------
# MÓDULO: Tomar pedido de un cliente
# -------------------------------------------------------
def tomar_pedido(numero_cliente):
    """
    Permite al cliente seleccionar productos del menú.
    Retorna la lista de productos seleccionados.
    """
    pedido = []
    ids_validos = [item[0] for item in menu]

    print(f"\n  >>> CLIENTE #{numero_cliente} - Seleccione productos")
    print("  (Ingrese el número del producto, 0 para terminar)\n")

    while True:
        try:
            opcion = int(input("  Producto #: "))
        except ValueError:
            print("  ⚠ Ingrese un número válido.")
            continue

        if opcion == 0:
            if not pedido:
                print("  ⚠ Debe seleccionar al menos un producto.")
                continue
            break
        elif opcion in ids_validos:
            # Buscar el producto en el menú
            producto = next(p for p in menu if p[0] == opcion)
            pedido.append(producto)
            print(f"  ✓ Agregado: {producto[1]}")
        else:
            print(f"  ⚠ Opción inválida. Elija entre {ids_validos}.")

    return pedido

# -------------------------------------------------------
# MÓDULO: Generar e imprimir factura del cliente
# -------------------------------------------------------
def generar_factura(numero_cliente, pedido):
    """
    Imprime la factura detallada del cliente con descuentos aplicados.
    Retorna el total pagado y el total ahorrado.
    """
    print("\n" + "=" * 58)
    print(f"   FACTURA - CLIENTE #{numero_cliente}")
    print("=" * 58)
    print(f"  {'Producto':<22} {'P.Base':>9} {'P.Final':>9} {'Ahorro':>8}")
    print("-" * 58)

    total_base    = 0
    total_final   = 0
    total_ahorro  = 0

    for producto in pedido:
        _, nombre, categoria, precio_base = producto
        precio_final, aplica_promo = calcular_precio_final(producto)

        ahorro = precio_base - precio_final
        etiqueta = " ★" if aplica_promo else ""

        print(f"  {nombre:<22} ${precio_base:>7,} ${precio_final:>7,.0f} ${ahorro:>6,.0f}{etiqueta}")

        total_base   += precio_base
        total_final  += precio_final
        total_ahorro += ahorro

    print("-" * 58)
    print(f"  {'SUBTOTAL ORIGINAL':<22} ${total_base:>7,}")
    print(f"  {'DESCUENTOS APLICADOS':<22} ${total_ahorro:>7,.0f}")
    print(f"  {'TOTAL A PAGAR':<22} ${total_final:>7,.0f}")

    if total_ahorro > 0:
        print(f"\n  ★ Promo aplicada en productos '{CATEGORIA_OBJETIVO}' > ${UMBRAL_PRECIO:,}")
    else:
        print(f"\n  Sin descuentos aplicados en este pedido.")

    print("=" * 58)

    return total_final, total_ahorro

# -------------------------------------------------------
# MÓDULO: Resumen general del día
# -------------------------------------------------------
def resumen_general(registros):
    """
    Muestra el consolidado de ventas de todos los clientes atendidos.
    """
    print("\n" + "=" * 58)
    print("        RESUMEN GENERAL DE VENTAS")
    print("=" * 58)
    print(f"  {'Cliente':<12} {'Total Pagado':>14} {'Total Ahorrado':>16}")
    print("-" * 58)

    gran_total   = 0
    gran_ahorro  = 0

    for num_cliente, total, ahorro in registros:
        print(f"  Cliente #{num_cliente:<4}  ${total:>12,.0f}   ${ahorro:>13,.0f}")
        gran_total  += total
        gran_ahorro += ahorro

    print("-" * 58)
    print(f"  {'TOTAL GENERAL':<12}  ${gran_total:>12,.0f}   ${gran_ahorro:>13,.0f}")
    print(f"\n  Clientes atendidos: {len(registros)}")
    print("=" * 58)

# -------------------------------------------------------
# PROGRAMA PRINCIPAL
# -------------------------------------------------------
def main():
    print("\n" + "=" * 58)
    print("   BIENVENIDO AL SISTEMA DE FACTURACIÓN")
    print("   Restaurante - Gestión de Pedidos")
    print("=" * 58)

    registros      = []
    numero_cliente = 0

    while numero_cliente < MAX_CLIENTES:
        numero_cliente += 1

        mostrar_menu()
        pedido = tomar_pedido(numero_cliente)
        total, ahorro = generar_factura(numero_cliente, pedido)
        registros.append((numero_cliente, total, ahorro))

        # Preguntar si hay otro cliente
        if numero_cliente < MAX_CLIENTES:
            continuar = input("\n  ¿Hay otro cliente? (s/n): ").strip().lower()
            if continuar != "s":
                break
        else:
            print(f"\n  Se alcanzó el límite de {MAX_CLIENTES} clientes.")

    resumen_general(registros)
    print("\n  ¡Gracias! Sesión finalizada.\n")

# --- Punto de entrada ---
if __name__ == "__main__":
    main()