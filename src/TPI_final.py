import math
import unicodedata

PRECIO_MAXIMO = 1_000_000
# Conectores que formatear_titulo deja en minúscula (salvo al inicio)
PALABRAS_MENORES = {"de", "del", "la", "las", "el", "los", "y", "con", "en", "a", "al", "para"}

# Diccionario con los productos de ejemplo: código -> datos del producto
inventario = {
    1: {"nombre": "Manzana",
        "descripcion": "Fruta fresca y deliciosa",
        "cantidad": 10,
        "precio": 1,
        "categoria": "Frutas"},
    2: {"nombre": "Naranja",
        "descripcion": "Fruta ácida pero dulce",
        "cantidad": 20,
        "precio": 2,
        "categoria": "Frutas"},
    3: {"nombre": "Pera",
        "descripcion": "Fruta fresca pero se pudre rápido",
        "cantidad": 30,
        "precio": 3.5,
        "categoria": "Frutas"},
    4: {"nombre": "Pomelo",
        "descripcion": "Fruta ácida pero corta la sed",
        "cantidad": 50,
        "precio": 0.5,
        "categoria": "Frutas"},
    5: {"nombre": "Vigilante",
        "descripcion": "Factura con dulce de membrillo",
        "cantidad": 20,
        "precio": 30,
        "categoria": "Panadería"},
    6: {"nombre": "Bola de Fraile",
        "descripcion": "Factura redonda rellena de dulce de leche",
        "cantidad": 40,
        "precio": 50,
        "categoria": "Panadería"},
    7: {"nombre": "Churro",
        "descripcion": "Factura con relleno de dulce de leche y baño de chocolate",
        "cantidad": 40,
        "precio": 30.50,
        "categoria": "Panadería"}
}

codigo_actual = 8

# Función del menú interactivo
def mostrar_menu():
    print("Menú de Gestión de Inventario:")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Buscar producto")
    print("6. Reporte de Bajo Stock")
    print("7. Salir")

def normalizar(texto):
    """Pasa a minúsculas y quita tildes y diéresis, conservando la 'ñ'."""
    # Separa letras con tilde o diéresis en letra base + marca combinante (NFD).
    descompuesto = unicodedata.normalize("NFD", texto.lower())
    # 'Mn' = marca no espaciada (signos que se combinan sobre otra letra); '\u0303' es la virgulilla de 'ñ'.
    return "".join(
        c for c in descompuesto if c == "\u0303" or unicodedata.category(c) != "Mn"
    )

def pedir_entero(mensaje):
    """Pide un número entero por consola y repite el pedido hasta que sea válido."""
    while True:  # Se repite hasta que el usuario ingrese un dato válido
        try:
            texto = pedir_texto(mensaje)  # Lo que escribió el usuario (input siempre devuelve str)
            if "_" in texto:  # int() acepta guiones bajos (1_000 = 1000); acá se rechazan
                raise ValueError  # Mismo error que lanzaría int(), para ir al except
            return int(texto)  # Convierte a entero y sale de la función con ese valor
        except ValueError:  # El texto no es un entero válido (letras, decimales, guion bajo)
            print("Debe ingresar un número entero. Intente nuevamente.")

def pedir_float(mensaje):
    """Pide un número decimal (con punto o coma) y repite el pedido hasta que sea válido."""
    while True:  # Se repite hasta que el usuario ingrese un dato válido
        try:
            texto = pedir_texto(mensaje)  # Lo que escribió el usuario (input siempre devuelve str)
            if "_" in texto:  # float() acepta guiones bajos (1_00 = 100); acá se rechazan
                raise ValueError  # Mismo error que lanzaría float(), para ir al except
            valor = float(texto.replace(",", "."))  # Acepta coma decimal: "3,5" pasa a "3.5"
            if not math.isfinite(valor):  # Rechaza nan, inf y números enormes como 1e999
                raise ValueError  # Mismo error, para ir al except
            return valor  # Número válido: sale de la función con ese valor
        except ValueError:  # El texto no es un número válido o tiene un guion bajo
            print("Debe ingresar un número (por ejemplo: 3.5 o 3,5). Intente nuevamente.")

def pedir_texto(mensaje):
    """Pide un texto por consola y lo devuelve tal cual lo escribió el usuario."""
    return input(mensaje)

def pedir_texto_valido(mensaje):
    """Pide un texto de al menos 3 caracteres con al menos una letra; si no, lo vuelve a pedir."""
    while True:
        texto = pedir_texto(mensaje).strip()
        if len(texto) >= 3 and any(caracter.isalpha() for caracter in texto):
            return texto
        print("Debe ingresar al menos 3 caracteres e incluir al menos una letra (ejemplo: uva). Inténtelo de nuevo.")

def formatear_titulo(texto):
    """Pone mayúscula inicial en cada palabra, salvo los conectores de PALABRAS_MENORES (excepto al inicio)."""
    palabras = texto.lower().split()
    resultado = []
    for i, palabra in enumerate(palabras):
        if i > 0 and palabra in PALABRAS_MENORES:
            resultado.append(palabra)
        else:
            resultado.append(palabra.capitalize())
    return " ".join(resultado)

def registrar_producto():
    global codigo_actual
    print("***Registrar producto***\n")
    nombre_producto = formatear_titulo(pedir_texto_valido("Ingrese el nombre del producto: "))

    # Verificar si el producto ya está en el inventario por nombre
    producto_existente = False
    for datos in inventario.values():
        if normalizar(datos["nombre"]) == normalizar(nombre_producto):
            producto_existente = True
            break

    if producto_existente:
        print("ESE PRODUCTO YA SE ENCUENTRA EN EL STOCK")
        print()
    else:
        descripcion = pedir_texto_valido("Ingrese la descripción del producto: ").capitalize()
        cantidad = pedir_entero("Ingrese la cantidad: ")
        while cantidad < 0:
            print("LA CANTIDAD NO PUEDE SER NEGATIVA. Reingrese la cantidad")
            cantidad = pedir_entero("Ingrese nuevamente la cantidad: ")
        precio = pedir_float("Ingrese el precio del producto: ")
        while not (0 < precio <= PRECIO_MAXIMO):
            print(f"EL PRECIO DEBE SER MAYOR A CERO Y NO SUPERAR {PRECIO_MAXIMO}. Reingrese el precio")
            precio = pedir_float("Ingrese nuevamente el precio del producto: ")
        categoria = formatear_titulo(pedir_texto_valido("Ingrese la categoría: "))

        # Agregar el producto al inventario
        inventario[codigo_actual] = {
            "nombre" : nombre_producto,
            "descripcion": descripcion,
            "cantidad": cantidad,
            "precio": precio,
            "categoria": categoria}

        print(f"Producto {nombre_producto} registrado exitosamente con el código {codigo_actual}")
        # Incrementar el código para el siguiente producto
        codigo_actual += 1
        print()

def mostrar_productos():
    print()
    print("*** Mostrar productos ***\n")
    if not inventario: # verifica si el inventario está vacío
        print("El inventario está vacío.") # si está vacío se muestra mensaje por pantalla
    else:
        for codigo, datos in inventario.items(): # devuelve tupla (clave, valor): (código único del producto, diccionario con sus datos)
            print(f"Código: {codigo}")
            print(f"Nombre: {datos['nombre']}")
            print(f"Descripción: {datos['descripcion']}")
            print(f"Cantidad: {datos['cantidad']}")
            print(f"Precio: {datos['precio']:.2f}")
            print(f"Categoría: {datos['categoria']}")
            print("-" * 30)

def actualizar_producto():
    print()
    print("*** Actualizar Producto ***\n")
    codigo = pedir_entero("Ingrese el código del producto que desea actualizar: ")
    print()
    if codigo in inventario:
        print(f"Actualmente hay {inventario[codigo]['cantidad']} unidades en stock de {inventario[codigo]['nombre']}")
        print()
        nueva_cantidad = pedir_entero("Ingrese la nueva cantidad: ")
        while nueva_cantidad < 0:
            print("LA CANTIDAD NO PUEDE SER NEGATIVA. Reingrese cantidad")
            nueva_cantidad = pedir_entero("Ingrese la nueva cantidad: ")
        inventario[codigo]["cantidad"] = nueva_cantidad
        print()
        print("El Producto", inventario[codigo]["nombre"], "se actualizó con éxito.")
        print()
    else:
        print("Producto no encontrado.")
        print()

def eliminar_producto():
    print()
    print("*** Eliminar producto ***\n")
    codigo = pedir_entero("Ingrese el código del producto que desea eliminar: ")
    print()
    if codigo in inventario:
        producto_borrado = inventario[codigo]["nombre"]
        del inventario[codigo]
        print(f"Producto {producto_borrado} con código {codigo} eliminado con éxito.")
    else:
         print("Producto no encontrado.")
    print()

def buscar_producto():
    print()
    print("*** Buscar producto ***\n")
    codigo = pedir_entero("Ingrese el código del producto a buscar: ") # se le solicita al usuario que ingrese el código correspondiente a un producto
    print()
    if codigo in inventario: # si el código existe en el inventario se guardan datos en una variable y luego se muestran
        datos = inventario[codigo]
        print("Nombre:", datos['nombre'])
        print("Descripción:", datos['descripcion'])
        print("Cantidad:", datos['cantidad'])
        print(f"Precio: {datos['precio']:.2f}")
        print("Categoría:", datos['categoria'])
        print()
    else:
        print("Producto no encontrado.")
        print()

def reporte_bajo_stock():
    print()
    print("*** Reporte de Bajo Stock ***")
    limite = pedir_entero("Ingrese el límite de stock para generar el reporte: ")
    while limite < 0:
        print()
        print("El límite no puede ser negativo. Reingrese el valor")
        print()
        limite = pedir_entero("Ingrese el límite de stock para generar el reporte: ")
    print()
    print(f"Productos con stock igual o inferior a {limite}:")
    print()
    productos_bajo_stock = False  # Variable para analizar si hay productos con bajo stock
    for codigo, datos in inventario.items():
        if datos["cantidad"] <= limite:
            productos_bajo_stock = True  # Se encontró al menos un producto con bajo stock
            print("Código:", codigo)
            print("Nombre:", datos['nombre'])
            print("Cantidad:", datos['cantidad'])
            print()

    if not productos_bajo_stock:
        print("No hay productos con bajo stock.")
        print()

def main():
    while True:
        mostrar_menu()
        print()
        opcion = pedir_entero("Seleccione una opción: ")
        if opcion == 1:
            registrar_producto()
        elif opcion == 2:
            mostrar_productos()
        elif opcion == 3:
            actualizar_producto()
        elif opcion == 4:
            eliminar_producto()
        elif opcion == 5:
            buscar_producto()
        elif opcion == 6:
            reporte_bajo_stock()
        elif opcion == 7:
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# Para que el programa solo arranque si lo ejecuta directamente.
# Si alguien importa el archivo para reutilizar las funciones, el menú no se dispara solo
if __name__ == "__main__":
    main()
