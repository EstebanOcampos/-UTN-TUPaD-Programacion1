print("--- BIENVENIDO A LA ARENA --- ")

#variables iniciales
vida_gladiador = 100
vida_enemigo = 100
posiones_de_vida = 3
ataque_pesado = 15
ataque_enemigo = 12
turno_gladiador = True

nombre_gladiador =""
#validamos el nombre del gladiador
while not nombre_gladiador.isalpha():
    nombre_gladiador = input("Ingrese el nombre del gladiador: ").lower().strip()
    if not nombre_gladiador.isalpha():
        print(f"Nombre del Gladiador: {nombre_gladiador}")
        print("Error: Solo se permiten letras")

print(f"Nombre del Gladiador: {nombre_gladiador}")

# === INICIO DEL COMBATE === 
while vida_gladiador > 0 and vida_enemigo > 0:
    turno_gladiador = True
    while turno_gladiador:
        print(f"{nombre_gladiador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {posiones_de_vida}")
        # validamos las opciones del menu de combate del jugador
        menu_gladiador = ""
        while not menu_gladiador.isdigit() or (menu_gladiador != "1" and menu_gladiador != "2" and menu_gladiador != "3"):#
            print(f"menu de combate:")
            menu_gladiador = input("""
                        1. Ataque Pesado  
                        2. Ráfaga Veloz (Requiere uso de for)  
                        3. Curar 
                        """).strip()
            if not menu_gladiador.isdigit():
                print("Error: ingrese solo numeros")
            elif menu_gladiador != "1" and menu_gladiador != "2" and menu_gladiador != "3": 
                print("Error: ingrese un valor dentro del rango: (1, 2 o 3)")

        #menu de combate 
        match menu_gladiador:
            #Ataque pesado
            case "1":
                if vida_enemigo < 20:
                    golpe_critico = ataque_pesado * 1.5
                    vida_enemigo -= golpe_critico
                    print(f"GOLPE CRITICO: Atacaste al enemigo por {golpe_critico} puntos de daño")
                else:
                    vida_enemigo -= ataque_pesado 
                    print(f"Atacaste al enemigo con Ataque Pesado causando {ataque_pesado} de daño")
                turno_gladiador = False
            # rafaga veloz
            case "2":
                print("¡Inicias una ráfaga de golpes! ")
                for i in range(1,4):
                    vida_enemigo -= 5
                    print("Golpe conectado por 5 de daño")
                turno_gladiador = False
            #Curar
            case "3":
                if posiones_de_vida > 0:
                   vida_gladiador += 30 
                   posiones_de_vida -= 1
                else:
                    print("¡No quedan pociones!")
                turno_gladiador = False
    #ataque enemigo
    if vida_enemigo > 0 :
        vida_gladiador -= ataque_enemigo
        print(f"¡El enemigo te atacó por 12 puntos de daño! tu vida callo a {vida_gladiador}")  
    # === NUEVO TURNO === 
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")  
elif vida_gladiador <= 0:
    print("DERROTA. Has caído en combate.")
        
