# ejercicio 1
print("Holas Mundo!")

# ejercicio 2

nombre = input("ingrese su nombre: ")
print(f"Hola {nombre}! ")

# ejercicio 3

nombre = input("ingrese su nombre: ")
apellido = input("ingrese su apellido: ")
edad = int(input("ingrese su edad: "))
residencia = input("ingrese su residencia: ")

print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}")

# ejercicio 4

import math

radio_circulo = float(input("ingrese el radio del circulo: "))
perimetro_circulo = 2 * math.pi * radio_circulo
area_circulo = math.pi * (radio_circulo)**2

print(f"""Perimetro del circulo = {perimetro_circulo}
area del circulo = {area_circulo}""")

# ejercicio 5

cantidad_segundos = float(input("ingrese cantidad de segundos: "))
cantidad_horas = cantidad_segundos/3600
print(f"cantidad de segundos ingresados {cantidad_segundos} y convertidos en hora son {cantidad_horas}")

# ejercicio 6 

numero = int(input("ingrese un numero"))
print(f"""
        {numero} x 0 = {numero * 0}
        {numero} x 1 = {numero * 1}
        {numero} x 2 = {numero * 2}
        {numero} x 3 = {numero * 3}
        {numero} x 4 = {numero * 4}
        {numero} x 5 = {numero * 5}
        {numero} x 6 = {numero * 6}
        {numero} x 7 = {numero * 7}
        {numero} x 8 = {numero * 8}
        {numero} x 9 = {numero * 9}
        {numero} x 10 = {numero * 10}""")

# ejercicio 7

primer_numero = int(input("ingrese un numero entero (distinto de 0): "))
segundo_numero = int(input("ingrese un numero entero (distinto de 0): "))
suma = primer_numero + segundo_numero
resta = primer_numero - segundo_numero
multiplicacion = primer_numero * segundo_numero
divicion = primer_numero / segundo_numero

print(f"suma: {suma}, resta: {resta}, multiplicacion: {multiplicacion}, divicion: {divicion}")

# ejercicio 8

peso = float(input("ingrese su peso: "))
altura = float(input("ingrese su altura: "))
masa_corporal = peso/(altura)**2

print(f"su indice de masa corporal es: {masa_corporal}")

# ejercicio 9
grados_celsius = float(input("ingrese una temperatura en grados cilsius; "))
grados_fahrenheit = (9/5*grados_celsius) + 32
print(f"equivalencia en grados fahrenheit: {grados_fahrenheit}")

# ejercicio 10
primer_numero = float(input("ingrese un numero"))
segundo_numero = float(input("ingrese un numero"))
tercer_numero = float(input("ingrese un numero"))
promedio = primer_numero + segundo_numero + tercer_numero / 3
print(f"el promedio es: {promedio}")