print("Escape room: La Bóveda")

#variahbles iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_cerradura = 0

#validamos el nombre del agente
nombre_agente = ""
while not nombre_agente.isalpha():
    nombre_agente = input("Ingrese nombre del agente: ").lower().strip()
    if not nombre_agente.isalpha():
        print("Error: ingrese un nombre valido")

#menu repetitivo
while True:
    #validar opciones menu
    opciones_menu = ""
    while not opciones_menu.isdigit() or (opciones_menu != "1" and opciones_menu != "2" and opciones_menu != "3"): 
        opciones_menu = input("""
                1. Forzar cerradura
                2. Hackear panel
                3. Descansar
                """)
        if not opciones_menu.isdigit():
            print("Error: ingrese un valor permitido")
        elif opciones_menu != "1" and opciones_menu != "2" and opciones_menu != "3":
            print("Error: ingrese 1, 2 o 3.")
    #menu   
    match opciones_menu:
        case "1":
            energia -= 20
            tiempo -= 2
            forzar_cerradura +=1
            if forzar_cerradura == 3:
                alarma = True
                print("Forzaste demasiado la cerradura y salto la alarma")

            if energia < 40:
                print("Riesgo de alarma")
                numero_alarma = ""
                while not numero_alarma.isdigit() or (numero_alarma != "1" and numero_alarma != "2" and numero_alarma != "3"):
                    numero_alarma = input("Ingrese un numero en el rango(1-3): ")
                    if not numero_alarma.isdigit():
                        print("Error: ingrese un valor permitido")
                    elif (numero_alarma != "1" and numero_alarma != "2" and numero_alarma != "3"):
                        print("Error: ingrese 1, 2 o 3.")
                if numero_alarma == 3:
                    alarma = True
                    print("se activo la alarma")
            if not alarma:
                cerraduras_abiertas +=1
                print(f"Cerradura abierta Llevas {cerraduras_abiertas}/3")
        #Hakear panel
        case "2":
            forzar_cerradura = 0
            energia -= 10
            tiempo -= 3
            for i in range(1,5):
                letra = ""
                while len(letra) != 1 or not letra.isalpha():
                    letra = input(f"Ingrese una letra {i}").lower().strip()
                    if len(letra) != 1:
                        print("Error: Ingrese una letra")
                    elif  not letra.isalpha():
                        print("Error: ingresa un valor permitido")
                codigo_parcial += letra
            print(f"codigo acumulado: {codigo_parcial}/8")
            if len(codigo_parcial) >= 8:
                if cerraduras_abiertas < 3:
                    cerraduras_abiertas += 1
                    codigo_parcial = ""
                    print(f"Exito: abriste una cerradura{cerraduras_abiertas}")
        #Descansar
        case "3":
            forzar_cerradura = 0
            tiempo -= 1
            energia += 15
            if energia > 100:
                energia = 100
            if alarma:
                energia -=10
                print("alarma activada perdes 10 de energia")
            print(f"Descansaste: energia {energia} tiempo {tiempo}") 
    # 1 Bloqueo por alarma
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("DERROTA: Activaste el bloqueo por alarma.")
        break    
    # 2 Victoria
    elif cerraduras_abiertas == 3:
        print(f"VICTORIA: Felicidades Agente {nombre_agente} Lograste abrir la boveda.")
        break   
    # 3 Derrota por energía o tiempo
    elif energia <= 0 or tiempo <= 0:
        print(f"DERROTA: Quedaste sin tiempo {tiempo} o energía {energia} para continuar.")
        break
        