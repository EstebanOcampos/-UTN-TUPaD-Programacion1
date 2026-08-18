
print("Acompañame a simular una compra en un kiosco: ")

# primero validamos que el nombre este correcto
while True:
    nombre_cliente = input("ingrese su nombre: ").title()
    if nombre_cliente.isalpha():
        print("el nombre se ingreso correctamente")
        break
    else:
        print("Error: ingrese un nombre correcto")

# validamos que la cantidad de productos este correctamente ingresado

while True :
    cantidad_productos = input("ingrese la cantidad de productos: (mayor a 0): ")
    if cantidad_productos.isdigit():
        cantidad_productos_int = int(cantidad_productos)
        if cantidad_productos_int > 0:
            print("cantidad de productos ingresados correctamente")
            break
        print("ingrese un valor mayor a 0")
        continue
    else:
        print("Error: ingrese un valor valido")

#validamos cada producto
resumen_compra = ""
suma_total = 0
total_sin_descuento = 0
total_con_descuento = 0

for producto in range(1,cantidad_productos_int+1):
    precio_producto = ""
    while not precio_producto.isdigit():
        precio_producto = input(f"ingrese el precio del producto {producto}: ")
        if precio_producto.isdigit():
            print("precio del producto ingresado correctamente")
            precio_producto_int = int(precio_producto)
        else:
            print("Error: ingrese un valor valido")

    #validamos si el producto tiene descuento
    validar_descuento = ""
    while validar_descuento != "S" and validar_descuento != "N":
        validar_descuento = input("ingrese si su producto contiene descuento S/N: " ).upper()
        if validar_descuento != "S" and validar_descuento != "N":
            print("Error: Ingrese solo 'S' o 'N'")
    if validar_descuento == "S":
        precio_producto_int = precio_producto_int-(precio_producto_int * 0.1)
        total_con_descuento += precio_producto_int
    else:
        total_sin_descuento += precio_producto_int

    suma_total += int(precio_producto)

    resumen_compra += f"Producto {producto} - Precio: {int(precio_producto)} Descuento (S/N): {validar_descuento}\n"


# mostramos por pantalla
print(f"""
    cliente: {nombre_cliente}
    cantidad de productos: {cantidad_productos_int}
    {resumen_compra}

    Total sin descuentos: {total_sin_descuento}
    total con descuentos: {total_con_descuento}
    ahorro: {suma_total-total_sin_descuento - total_con_descuento}
    promedio por producto: {suma_total/cantidad_productos_int:.2f} 
""")