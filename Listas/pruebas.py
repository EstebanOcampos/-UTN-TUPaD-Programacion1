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
