from productos import productos


# Mostrar productos
def mostrar_productos():

    texto = ""

    for producto in productos:

        texto += (
            f"Código: {producto['codigo']} | "
            f"Nombre: {producto['nombre']} | "
            f"Precio: ${producto['precio']:.2f} | "
            f"Cantidad: {producto['cantidad']}\n"
        )

    return texto


# Comprar un producto
def comprar_producto(codigo, cantidad):

    for producto in productos:

        if producto["codigo"] == codigo:

            if cantidad <= 0:
                return "Ingrese una cantidad válida."

            if producto["cantidad"] >= cantidad:

                producto["cantidad"] -= cantidad

                total = producto["precio"] * cantidad

                return f"Compra realizada.\nTotal a pagar: ${total:.2f}"

            else:

                return "No hay suficiente inventario."

    return "Producto no encontrado."


# Agregar un producto
def agregar_producto(codigo, nombre, precio, cantidad):

    for producto in productos:

        if producto["codigo"] == codigo:
            return "Ese código ya existe."

    productos.append({
        "codigo": codigo,
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    })

    return "Producto agregado correctamente."


# Eliminar un producto
def eliminar_producto(codigo):

    for producto in productos:

        if producto["codigo"] == codigo:

            productos.remove(producto)

            return "Producto eliminado."

    return "Producto no encontrado."


# Buscar un producto
def buscar_producto(codigo):

    for producto in productos:

        if producto["codigo"] == codigo:

            return (
                f"Código: {producto['codigo']}\n"
                f"Nombre: {producto['nombre']}\n"
                f"Precio: ${producto['precio']:.2f}\n"
                f"Cantidad: {producto['cantidad']}"
            )

    return "Producto no encontrado."