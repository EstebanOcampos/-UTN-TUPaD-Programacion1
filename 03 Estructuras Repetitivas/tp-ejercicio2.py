
print("Acceso al Campus y Menú Seguro")
cantidad_intentos = 3
usuario_correcto = "alumno"
clave_correcta = "python123"
registro_acceso = ""
cont_intentos = 0
acceso = ""

# limitamos la cantidad de intentos de entrada a la cuenta con un for
for i in range(cantidad_intentos, 0,-1):
    cont_intentos += 1
    usuario = input(f"ingrese su usuario: quedan {i} intentos ").lower().strip()
    password = input(f"ingrese su contraseña: quedan {i} intentos ").lower().strip()
    if usuario == usuario_correcto and password == clave_correcta:
        # menu repetitivo con while
        salida = ""
        while salida != "salida":
            acceso = "concedido"
            indice_menu = (input("""
             1. Ver estado de inscripción (mostrar “Inscripto”) 
             2. Cambiar clave (pedir nueva clave y confirmación; deben coincidir) 
             3. Mostrar mensaje motivacional (1 frase) 
             4. Salir 
             """))
            # validar indice menu
            if indice_menu.isdigit() and (1 <= int(indice_menu) <= 4):
                indice_menu_int = int(indice_menu)
                #menu
                match indice_menu_int:
                    case 1:
                        print("Inscripto")
                    case 2:
                        nueva_clave = input("ingrese su nueva clave: ").lower().strip()
                        confirmar_clave = input("confirme su clave: ").lower().strip()
                        if len(nueva_clave) >= 6:
                            if nueva_clave == confirmar_clave:
                                password = nueva_clave
                                print("clave cambiada con exito")
                            else:
                                print("Las contraseñas no coinciden")
                        else:
                            print("la clave debe tener minimo 6 caracteres")
                    case 3:
                        print("No te rindas. Cada intento te acerca un poco más a tu objetivo. Seguí adelante, aprendé de cada error y confiá en vos. ¡Todavía podés lograrlo!")
                    case 4:
                        salida = "salida"
            else:
                print("Error: ingrese un indice valido")

        registro_acceso += f"""Intento {cont_intentos}/3 - Usuario: {usuario_correcto} 
                Clave: {password} 
                Acceso: {acceso} \n"""
        break    
    elif cont_intentos == 3:
        print("Cuenta bloqueada")
    else:
        print("contraseña incorrecta")
        acceso = "denegado"

    registro_acceso += f"""Intento {cont_intentos}/3 - Usuario: {usuario_correcto} 
                Clave: {password} 
                Acceso: {acceso} \n"""



