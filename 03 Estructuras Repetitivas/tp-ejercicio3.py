print("Agendas de turnos con nombres")

# Cantidad de turnos disponibles
lunes = 4
martes = 3

turno_lunes_1 = ""
turno_lunes_2 = ""
turno_lunes_3 = ""
turno_lunes_4 = ""

turno_martes_1 = ""
turno_martes_2 = ""
turno_martes_3 = ""

# validamos el nombre del operador
nombre = ""
while not nombre.isalpha():
    nombre = input("Ingrese su nombre: ").lower()
    if not nombre.isalpha():
        print("Error: ingrese su nombre en el formato permitido")

# menu repetitivo
salir = ""
while salir != "salir":
    indice_sistema = input("""
    1. Reservar turno
    2. Cancelar turno (por nombre)
    3. Ver agenda del dia
    4. Ver resumen general
    5. Cerrar sistema """)

    if indice_sistema.isdigit():
        match indice_sistema:
            # reservar turno
            case "1":
                dia_turno = ""
                while dia_turno != "1" and dia_turno != "2":
                    dia_turno = input("Elegir dia del turno (1=Lunes, 2=Martes): ")
                    if dia_turno != "1" and dia_turno != "2":
                        print("Error: ingrese un valor valido (1=Lunes, 2=Martes)")

                # lunes
                if dia_turno == "1":
                    if lunes > 0:
                        nombre_de_paciente = ""
                        while not nombre_de_paciente.isalpha():
                            nombre_de_paciente = input("ingrese el nombre del paciente: ").lower()
                            if not nombre_de_paciente.isalpha():
                                print("Datos invalidos, ingrese un nombre en formato correcto")

                        # Verificamos que el paciente no tenga turno
                        if (nombre_de_paciente != turno_lunes_1 and nombre_de_paciente != turno_lunes_2 and nombre_de_paciente != turno_lunes_3 and nombre_de_paciente != turno_lunes_4):
                            if turno_lunes_1 == "":
                                turno_lunes_1 = nombre_de_paciente
                                lunes -= 1
                                print("turno 1 reservado correctamente.")
                            elif turno_lunes_2 == "":
                                turno_lunes_2 = nombre_de_paciente
                                lunes -= 1
                                print("turno 2 reservado correctamente.")
                            elif turno_lunes_3 == "":
                                turno_lunes_3 = nombre_de_paciente
                                lunes -= 1
                                print("turno 3 reservado correctamente.")
                            elif turno_lunes_4 == "":
                                turno_lunes_4 = nombre_de_paciente
                                lunes -= 1
                                print("turno 4 reservado correctamente.")
                        else:
                            print(f"Ya figira un turno asignado para {nombre_de_paciente}")
                    else:
                        print("No quedan turnos disponibles este día.")
                #martes
                elif dia_turno == "2":
                    if martes > 0:
                        nombre_de_paciente = ""
                        while not nombre_de_paciente.isalpha():
                            nombre_de_paciente = input("ingrese el nombre del paciente: ").lower()
                            if not nombre_de_paciente.isalpha():
                                print("Datos invalidos, ingrese un nombre en formato correcto")

                        # Verificamos que el paciente no tenga turno
                        if (nombre_de_paciente != turno_martes_1 and nombre_de_paciente != turno_martes_2 and nombre_de_paciente != turno_martes_3):
                            if turno_martes_1 == "":
                                turno_martes_1 = nombre_de_paciente
                                martes -= 1
                                print("turno 1 reservado correctamente.")
                            elif turno_martes_2 == "":
                                turno_martes_2 = nombre_de_paciente
                                martes -= 1
                                print("turno 2 reservado correctamente.")
                            elif turno_martes_3 == "":
                                turno_martes_3 = nombre_de_paciente
                                martes -= 1
                                print("Turno 3 reservado correctamente.")
                        else:
                            print(f"Ya figura un turno asignado para {nombre_de_paciente}")
                    else:
                        print("No quedan turnos disponibles este día.")
            # canselar turnos
            case "2":
                elegir_dia = ""
                while elegir_dia != "1" and elegir_dia != "2":
                    elegir_dia = input("elegir día (1=Lunes, 2=Martes): ")
                    if elegir_dia != "1" and elegir_dia != "2":
                        print("Error: ingrese 1 o 2")

                nombre_paciente = ""
                while not nombre_paciente.isalpha():
                    nombre_paciente = input("ingrese el nombre del paciente: ").lower()
                    if not nombre_paciente.isalpha():
                        print("ingrese un nombre válido.")

                # cancelar turnos lunes
                if elegir_dia == "1":
                    if nombre_paciente == turno_lunes_1:
                        turno_lunes_1 = ""
                        lunes += 1
                        print("turno 1 cancelado correctamente.")
                    elif nombre_paciente == turno_lunes_2:
                        turno_lunes_2 = ""
                        lunes += 1
                        print("turno 2 cancelado correctamente.")
                    elif nombre_paciente == turno_lunes_3:
                        turno_lunes_3 = ""
                        lunes += 1
                        print("turno 3 cancelado correctamente.")
                    elif nombre_paciente == turno_lunes_4:
                        turno_lunes_4 = ""
                        lunes += 1
                        print("turno 4 cancelado correctamente.")
                    else:
                        print("El paciente no tiene un turno este día.")
                # cancelar turnos martes
                elif elegir_dia == "2":
                    if nombre_paciente == turno_martes_1:
                        turno_martes_1 = ""
                        martes += 1
                        print("turno 1 cancelado correctamente.")
                    elif nombre_paciente == turno_martes_2:
                        turno_martes_2 = ""
                        martes += 1
                        print("turno 2 cancelado correctamente.")
                    elif nombre_paciente == turno_martes_3:
                        turno_martes_3 = ""
                        martes += 1
                        print("turno 3 cancelado correctamente.")
                    else:
                        print("El paciente no tiene un turno este día.")
            # agenda
            case "3":
                elegir_dia = ""
                while elegir_dia != "1" and elegir_dia != "2":
                    elegir_dia = input("Elegir día (1=Lunes, 2=Martes): ")
                    if elegir_dia != "1" and elegir_dia != "2":
                        print("Error: ingrese 1 o 2")

                #agenda lunes
                if elegir_dia == "1":

                    print("Agenda de lunes ")

                    if turno_lunes_1 == "":
                        print("Turno 1: (libre)")
                    else:
                        print(f"Turno 1: {turno_lunes_1}")
                    if turno_lunes_2 == "":
                        print("Turno 2: (libre)")
                    else:
                        print(f"Turno 2: {turno_lunes_2}")
                    if turno_lunes_3 == "":
                        print("Turno 3: (libre)")
                    else:
                        print(f"Turno 3: {turno_lunes_3}")
                    if turno_lunes_4 == "":
                        print("Turno 4: (libre)")
                    else:
                        print(f"Turno 4: {turno_lunes_4}")

                #agenda martes
                elif elegir_dia == "2":

                    print("Agenda de martes")

                    if turno_martes_1 == "":
                        print("Turno 1: (libre)")
                    else:
                        print(f"Turno 1: {turno_martes_1}")
                    if turno_martes_2 == "":
                        print("Turno 2: (libre)")
                    else:
                        print(f"Turno 2: {turno_martes_2}")
                    if turno_martes_3 == "":
                        print("Turno 3: (libre)")
                    else:
                        print(f"Turno 3: {turno_martes_3}")
            case "4":
                print("Resumen general")
                print(f"Turnos disponibles lunes: {lunes}")
                print(f"Turnos disponibles martes: {martes}")
                print(f"Turnos totales disponibles: {lunes + martes}")
            case "5":
                salir = "salir"
                print("usted Ha cerrado el sistema.")             
    else:
        print("Error: el valor ingresado es incorrecto")



