
#ejercicio 1

nota_estudiantes = [10,7,9,8,6,5,9,7,7,9]
total_promedio = 0
nota_mas_alta = nota_estudiantes[0]
nota_mas_baja = nota_estudiantes[0]

print("Lista completa de notas")
for nota in nota_estudiantes:
    print(f"{nota}")
    total_promedio += nota
    if nota > nota_mas_alta:
        nota_mas_alta = nota
    if nota < nota_mas_baja:
        nota_mas_baja = nota

print("Promedio de lista completa")
print(f"promedio total: {total_promedio / len(nota_estudiantes):.2f}")

print("nota mas alta y nota mas baja")
print(f"""
    nota mas alta: {nota_mas_alta}
    nota mas baja: {nota_mas_baja}
    """)


# ejercicio 2

lista_productos = []

for i in range(1,6):
    print("ingrese 5 productos a la lista")
    producto = input(f"producto numero: {i}").lower().strip()
    lista_productos.append(producto)
# utilizamos sorted() para generar una nueva lista ordenada
lista_productos_ordenados = sorted(lista_productos)
print(f"{lista_productos_ordenados}")

# elimininar un producto de la lista
eliminar_producto = input("desea eliminar un producto: S/N").lower().strip()

if eliminar_producto == "s":
    producto_a_eliminar = input("ingrese el producto a eliminar: ").lower().strip()
    if producto_a_eliminar in lista_productos:
        lista_productos.remove(producto_a_eliminar)
        print("producto eliminado de la lista")
        print(lista_productos)
    else:
        print("El producto no se encuentra en la lista") 


#ejercicio 3
import random
lista_numeros = []
numeros_pares = []
numeros_impares = []

# generamos numeros random entre 1 y 100 y guardamos en una lista
for i in range(1,16):
    lista_numeros.append(random.randint(0,100))

# recorremos la lista con numeros random
for numero in lista_numeros:
    if numero % 2 == 0:
        numeros_pares.append(numero)
    else:
        numeros_impares.append(numero)
        
print(f"""
    cantidad de numeros pares: {numeros_pares}
    cantidad de numeros impares: {numeros_impares}
    """)

#ejercicio 4

datos = [1,3,5,3,7,1,9,5,3]
datos_sin_repetir = []

for numero in datos:
    if not numero in datos_sin_repetir:
        datos_sin_repetir.append(numero)
for i in datos_sin_repetir:
    print(i)


#ejercicio 5

estudiantes = ["Lucas", "María", "Gonzalo", "Valentina", "Joaquín", "Sofía", "Mateo", "Camila"]

modificar_lista = int(input("""
                1.para ingresar un nombre
                2.para eliminar un nombre
                """))

if modificar_lista == 1:
    nuevo_nombre = input("ingrese el nombre a añadir en la lista: ").strip().title()
    estudiantes.append(nuevo_nombre)
elif modificar_lista == 2:
    for nombre in estudiantes:
        print(nombre)
    eliminar_nombre = input("ingrese el nombre a eliminar: ").strip().title()
    if eliminar_nombre in estudiantes:
        estudiantes.remove(eliminar_nombre)
    else:
        print("el nombre ingresado no se encuentra en la lista")

for estudiante in estudiantes:
    print(estudiante)


#ejercicio 6
lista_numeros = [1,2,3,4,5,6,7]
lista_numeros.insert(0,lista_numeros.pop(-1))

for numeros in lista_numeros:
    print(numeros)



#ejercicio 7
temperaturas_semana = [
    [12, 22],  
    [14, 25],  
    [11, 20],  
    [13, 24],  
    [15, 27],  
    [10, 19],  
    [12, 21]   
]

temperaturas_maximas = []
temperaturas_minimas = []
mayor_amplitud_termica = 0
for dia in temperaturas_semana:
    maxima = max(dia)
    minima = min(dia)

    temperaturas_maximas.append(maxima)
    temperaturas_minimas.append(minima)

    amplitud_termica = maxima - minima

    if amplitud_termica > mayor_amplitud_termica:
        mayor_amplitud_termica = amplitud_termica

promedio_temperatura_maxima = sum(temperaturas_maximas)/len(temperaturas_maximas)
promedio_temperatura_minimas = sum(temperaturas_minimas)/len(temperaturas_minimas)

print(f"""
    promedio de temperaturas maximas: {promedio_temperatura_maxima:.2f}
    promedio de temperaturas minimas: {promedio_temperatura_minimas:.2f}
    mayor amplitud termica de la semana: {mayor_amplitud_termica}
    """)



#ejercicio 8
notas = [
    [7,8,6],
    [9,4,9],
    [4,7,6],
    [7,6,10],
    [10,6,9]
    ]

materias = ["matematica","programacion","lengua"]

for i in range(len(notas)):
    nota = notas[i]
    promedio_x_estudiante = sum(nota)/len(nota)
    print(f"promedio del estudiante {i+1}: {promedio_x_estudiante:.2f}")

print("\n------promedio por materia------\n")
for i in range(len(materias)):
    suma_total_materias = 0
    for j in range(len(notas)):
        suma_total_materias += notas[j][i]
    print(f"promedio de la materia {materias[i]} es {suma_total_materias/len(notas)} ")



#ejercicio 9
ta_te_ti = [
    ["_","_","_"],
    ["_","_","_"],
    ["_","_","_"]
    ]

turno = "X"

can_jugadas = len(ta_te_ti) * len(ta_te_ti[0])

for i in range(can_jugadas):
    print(f"es el turno de {turno}")
    posicion_fila = int(input("ingrese la fila: "))
    posicion_columna = int(input("ingrese la columna: "))

    if turno == "X":
        ta_te_ti[posicion_fila][posicion_columna] = "X"
        turno = "O"
    else:
        ta_te_ti[posicion_fila][posicion_columna] = "O"
        turno = "X"

    print("Tablero actual:")
    for fila in ta_te_ti:
        for casilla in fila:
            print(casilla, end=" ")
        print()
        


#ejercicio 10
ventas = [
    [10, 12, 15, 8, 20, 25, 18], 
    [5,  8,  6,  9, 12, 15, 10],  
    [20, 22, 19, 21, 28, 30, 25], 
    [0,  2,  4,  1,  5,  8,  3]   
]

productos = ["Producto 1", "Producto 2", "Producto 3", "Producto 4"]
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

#total vendido x producto
for i in range(len(ventas)):
    ventas_x_productos = sum(ventas[i])
    print(f"el producto {productos[i]} vendio: {ventas_x_productos}")

print("\nventas de la semana")
#dia con mayores ventas
dia_mayor_venta = []
cont_filas = len(ventas)
cont_col = len(ventas[0])

for i in range(cont_col):
    dia_venta = 0
    for j in range(cont_filas):
       dia_venta += ventas[j][i]
    dia_mayor_venta.append(dia_venta)
    print(f"dia de venta {dias[i]}: {dia_venta}")

venta = max(dia_mayor_venta)
indice_venta = dia_mayor_venta.index(venta)

print(f"\nel dia de mayor venta fue : {dias[indice_venta]} con un total de {venta}")


#ejercicio 11
estudiantes = ["Ana","Carlos","María","Juan","Sofía","Pedro","Lucía","Diego","Valentina","Mateo"]

nombre = input("ingrese el nombre a buscar en la lista: ").title().strip()
if nombre in estudiantes:
    print(f"el nombre {nombre} se encuentra en la lista, en la posicion {estudiantes.index(nombre)+1}")
else:
    print("el nombre no se encuentra en la lista")



# ejercicio 12
numeros_enteros = []
cant_numeros = 8

#pedimos al usuario ingresar los numeros
print("Ingrese 8 numeros enteros")
for i in range(1,cant_numeros+1):
    numeros = int(input(f"ingrese el {i} numero: "))
    numeros_enteros.append(numeros)

#mostramos la lista de numeros
print("lista de numeros ingresados")
for numero in numeros_enteros:
    print(numero ,end=", ")

#mostramos la lista ordenada de menor a mayor
print("\nlista ordenada de menor a mayor")
menor_a_mayor = sorted(numeros_enteros)
for num in menor_a_mayor:
    print(num, end= ", ")

#mostramos la lista ordenada de mayor a menor
print("\nlista ordenada de mayor a menor")
mayor_a_menor = sorted(menor_a_mayor, reverse=True)
for num2 in mayor_a_menor:
    print(num2, end=", ")



#ejercicio 13
puntajes = [450, 1200, 875, 990, 300, 1500, 640]

#mostramos el puntaje mas alto y mas bajo
print(f"""
    puntaje mas alto: {max(puntajes)}
    puntaje mas bajo: {min(puntajes)}""")
#mostramos la lista ordenada de mayor a menor
print("lista ordenada de mayor a menor")
mayor_a_menor = sorted(puntajes, reverse=True)
for i in mayor_a_menor:
    print(i, end=", ")

#Indicar en qué posición del ranking se encuentra el puntaje 990.
print(f"\nel puntaje 990 se encuentra en la posicion {puntajes.index(990)}")