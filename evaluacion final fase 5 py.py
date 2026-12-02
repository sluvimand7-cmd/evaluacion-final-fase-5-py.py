

# ==========================================
# SISTEMA DE VENTAS DEL RESTAURANTE
# ==========================================

# MATRIZ DEL MENU
# Nombre, categoria y precio

menu = [
    ["Hamburguesa", "Comida rapida", 25000],
    ["Pizza", "Comida rapida", 35000],
    ["Jugo natural", "Bebidas", 8000],
    ["Perro caliente", "Comida rapida", 18000],
    ["Limonada", "Bebidas", 12000],
    ["Ensalada", "Saludable", 22000]
]

# DATOS DEL DESCUENTO
categoria_objetivo = "Comida rapida"
umbral = 20000
descuento = 0.15


# FUNCION PARA CALCULAR EL DESCUENTO
def calcular_descuento(total_categoria):
    if total_categoria > umbral:
        return total_categoria * descuento
    else:
        return 0


# ==========================================
# CICLO PARA ATENDER VARIOS CLIENTES
# ==========================================

while True:

    pedido = []

    print("\n====================================")
    print("       RESTAURANTE - NUEVA VENTA")
    print("====================================")

    # CICLO PARA AGREGAR VARIOS PRODUCTOS
    while True:

        print("\nMENU DEL RESTAURANTE")

        for i in range(len(menu)):
            print(
                i + 1, "-", menu[i][0],
                "|", menu[i][1],
                "| $", menu[i][2]
            )

        print("0 - Finalizar pedido")

        try:
            opcion = int(input("\nSeleccione el producto: "))
        except ValueError:
            print("Debe ingresar un numero.")
            continue

        if opcion == 0:
            break

        elif 1 <= opcion <= len(menu):

            producto = menu[opcion - 1]

            try:
                cantidad = int(input("Cuantas unidades desea?: "))
            except ValueError:
                print("Ingrese una cantidad valida.")
                continue

            if cantidad <= 0:
                print("La cantidad debe ser mayor que cero.")
                continue

            # CALCULAR SUBTOTAL
            subtotal = producto[2] * cantidad

            # GUARDAR PRODUCTO EN EL PEDIDO
            pedido.append([
                producto[0],
                producto[1],
                cantidad,
                producto[2],
                subtotal
            ])

            print("\nProducto agregado:", producto[0])
            print("Cantidad:", cantidad)
            print("Subtotal: $", subtotal)

            # PREGUNTAR SI DESEA AGREGAR OTRO PRODUCTO
            while True:

                continuar = input(
                    "\nDesea agregar otro producto? (S/N): "
                ).upper()

                if continuar == "S":
                    break

                elif continuar == "N":
                    break

                else:
                    print("Respuesta no valida. Escriba S o N.")

            if continuar == "N":
                break

        else:
            print("Seleccione una opcion valida.")

    # ==========================================
    # SUMAR LOS PRODUCTOS POR CATEGORIA
    # ==========================================

    totales_categoria = {}

    for producto in pedido:

        categoria = producto[1]
        subtotal = producto[4]

        if categoria in totales_categoria:
            totales_categoria[categoria] += subtotal
        else:
            totales_categoria[categoria] = subtotal

    # ==========================================
    # CALCULAR DESCUENTOS POR CATEGORIA
    # ==========================================

    descuentos_categoria = {}

    for categoria in totales_categoria:

        total_categoria = totales_categoria[categoria]

        if categoria.lower() == categoria_objetivo.lower():
            descuentos_categoria[categoria] = calcular_descuento(
                total_categoria
            )
        else:
            descuentos_categoria[categoria] = 0

    # ==========================================
    # GENERAR FACTURA
    # ==========================================

    print("\n====================================")
    print("          FACTURA DEL CLIENTE")
    print("====================================")

    total_base = 0
    total_descuento = 0
    total_pagar = 0

    if len(pedido) == 0:
        print("No se agregaron productos al pedido.")

    else:

        for producto in pedido:

            nombre = producto[0]
            categoria = producto[1]
            cantidad = producto[2]
            precio = producto[3]
            subtotal = producto[4]

            # DISTRIBUIR EL DESCUENTO ENTRE LOS PRODUCTOS
            total_categoria = totales_categoria[categoria]
            descuento_categoria = descuentos_categoria[categoria]

            descuento_producto = (
                subtotal / total_categoria
            ) * descuento_categoria

            subtotal_final = subtotal - descuento_producto

            print("\nProducto:", nombre)
            print("Categoria:", categoria)
            print("Cantidad:", cantidad)
            print("Precio unitario: $", precio)
            print("Subtotal: $", subtotal)
            print("Descuento: $", round(descuento_producto))
            print("Total del producto: $", round(subtotal_final))

            total_base += subtotal
            total_descuento += descuento_producto
            total_pagar += subtotal_final

    # ==========================================
    # RESUMEN DE LA FACTURA
    # ==========================================

    print("\n------------------------------------")
    print("TOTAL SIN DESCUENTO: $", round(total_base))
    print("DESCUENTO TOTAL: $", round(total_descuento))
    print("TOTAL A PAGAR: $", round(total_pagar))
    print("------------------------------------")

    # ==========================================
    # PREGUNTAR POR OTRO CLIENTE
    # ==========================================

    while True:

        nuevo_cliente = input(
            "\nDesea atender otro cliente? (S/N): "
        ).upper()

        if nuevo_cliente == "S":
            break

        elif nuevo_cliente == "N":
            print("\nRestaurante cerrado. Gracias por utilizar el sistema.")
            exit()

        else:
            print("Respuesta no valida. Escriba S o N.")


