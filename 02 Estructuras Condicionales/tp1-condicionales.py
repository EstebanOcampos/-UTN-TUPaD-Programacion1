# ejercicio 1

edad_usuario = int(input("ingrese su edad: "))

if edad_usuario > 18 :
    print("Es mayor de edad")

# ejercicio 2
nota_usuario = float(input("ingrese su nota: "))

if nota_usuario >= 6:
    print("Aprobado")
else:
    print("desaprobado")

# ejercicio 3

numero = int(input("ingrese un numero: "))
# utilizamos % para ver el resto de una divicion
if numero % 2 == 0:
    print("Ha ingresado un numero par")
else:
    print("por favor, ingrese un numero par")

# ejercicio 4

edad_usuario = int(input("Ingrese su edad: "))

if edad_usuario < 12: 
    print("Usted pertenece a la categoria de Niño/a")
elif 12 <= edad_usuario < 18:
    print("Usted pertenece a la categoria de Adolecente")
elif 18 <= edad_usuario < 30:
    print("Usted pertenece a la categoria de Adulto/a joven")
else:
    print("Usted pertenece a la categoria de Adulto/a")

# ejercicio 5

contraseña_usuario = input("Ingrese su contraseña: ")
# utilizamos la funcion len() para conocer la cartidad de elementos dentro de un string o lista
if 8 <= len(contraseña_usuario) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

#ejercicio 6

consumo_energia = int(input(" ingrese su consumo mensual de energia en kilovatios: "))

if consumo_energia < 150:
    print("Consumo bajo")
elif 150 <= consumo_energia <= 300:
    print("Consumo medio")
elif 300 < consumo_energia <= 500:
    print("Consumo alto")
else:
    print("Considere medidas de ahorro energético")

# ejercicio 7 

# utilizamos .lower() para asegurarse de que la palabra este en minuscula
palabra_usuario = input("ingrese una palabra o frase: ").lower()

ultima_letra = palabra_usuario[-1]

match ultima_letra:
    case "a":
        print(palabra_usuario,"!")
    case "e":
            print(palabra_usuario,"!")
    case "i":
            print(palabra_usuario,"!")
    case "o":
            print(palabra_usuario,"!")
    case "u":
            print( palabra_usuario,"!")
    case _:
            print(palabra_usuario)

# ejercicio 8 

nombre_usuario = input("Ingrese su nombre: ")
numero_usuario = int(input("""
                        ingrese 1 para: su nombre en mayusculas
                        ingrese 2 para: su nombre en minusculas
                        ingrese 3 para: su nombre con la primera letra en mayuscula """))

if numero_usuario == 1 or numero_usuario == 2 or numero_usuario == 3:
     match numero_usuario:
        case 1:
            print ("su nombre en mayusculas es: ", nombre_usuario.upper())
        case 2:
            print ("su nombre en mayusculas es: ", nombre_usuario.lower())
        case 3:
            print ("su nombre en mayusculas es: ", nombre_usuario.title())
else:
     print(" Error, ingrese un valor permitido (1,2,3)")

# ejercicio 9

magnitud_terremoto = int(input(" ingrese la magnitud del terremoto: "))

if magnitud_terremoto < 3:
     print("Muy leve (imperceptible)")
elif 3 <= magnitud_terremoto < 4:
     print("Leve (ligeramente perceptible)") 
elif 4 <= magnitud_terremoto < 5:
     print( "Moderado (sentido por personas, pero generalmente no causa daños)") 
elif 5 <= magnitud_terremoto < 6:
     print( "Fuerte (puede causar daños en estructuras débiles)") 
elif 6 <= magnitud_terremoto < 7:
     print( "Muy Fuerte (puede causar daños significativos)") 
else:
     print("Extremo (puede causar graves daños a gran escala)")

# ejercicio 10

hemisferio = input("ingrese su hemisferio (N/S)").strip().upper()
mes = int(input("ingrese su mes (1,2...12)"))
dia = int(input("ingrese su dia (1,2...31)"))

if hemisferio != "N" and hemisferio != "S":
    print("ingrese un valor valido (N/S)")
else:
    if hemisferio == "N":
            if (mes == 12 and dia >= 21) or (mes == 1 or mes == 2) or (mes == 3 and dia <= 20):
                print("invierno")    
            elif (mes == 3 and dia >= 21) or (mes == 4 or mes == 5) or (mes == 6 and dia <= 20):
                print("primavera")  
            elif (mes == 6 and dia >= 21) or (mes == 7 or mes == 8) or (mes == 9 and dia <= 20):
                print("verano")  
            elif (mes == 9 and dia >= 21) or (mes == 10 or mes == 11) or (mes == 12 and dia <= 20):
                print("otoño") 
    else:
        if (mes == 12 and dia >= 21) or (mes == 1 or mes == 2) or (mes == 3 and dia <= 20):
            print("verano")   
        elif (mes == 3 and dia >= 21) or (mes == 4 or mes == 5) or (mes == 6 and dia <= 20):
            print("otoño")  
        elif (mes == 6 and dia >= 21) or (mes == 7 or mes == 8) or (mes == 9 and dia <= 20):
            print("invierno")  
        elif (mes == 9 and dia >= 21) or (mes == 10 or mes == 11) or (mes == 12 and dia <= 20):
            print("primavera") 