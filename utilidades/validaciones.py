def validar_int(mensaje):
    bandera = False
    numero = input(mensaje)
    while not bandera:
        for i in range(len(numero)):
            match numero[i]:
                case "0"|"1"|"2"|"3"|"4"|"5"|"6"|"7"|"8"|"9" :
                    return int(numero)
                    # bandera = True
                case _:
                    print ("Invalido. Reingrese un numero:")
                    numero = input(mensaje)

# print(validar_int())

# def validar_str(mensaje):
#     bandera = False
#     cadena = input(mensaje)
#     while not bandera:
#         for i in range(len(cadena)):
#             if cadena[i] >= "a" or cadena[i]<= "z" and cadena[i] >= "A" or cadena[i] <= "z" or cadena != " ":
#                 return cadena
#             elif cadena == " ":
#                 print ("No hay datos ingresados. Por favor, ingrese una cadena")
#                 numero = input(mensaje)
#             else: 
#                 print ("No hay datos ingresados. Por favor, ingrese una cadena")
#                 numero = input(mensaje)



# def validar_str():
#     bandera = False
#     cadena = input("Inserte cadena: ")
    
#     while not bandera:
#         valido = False
#         contador_letras = 0

#           # 💡 Si la cadena está vacía (presionaste Enter sin escribir nada)
#         if cadena == "":
#             print("No hay datos ingresados. Por favor, ingrese una cadena")
#             cadena = input("Inserte cadena: ")
#             continue  # vuelve a pedir sin entrar al for


#         for i in range(len(cadena)):
#             if cadena[i] >= "a" and cadena[i]<= "z" or cadena[i] >= "A" and cadena[i] <= "Z" or cadena[i] == "ñ":
#                 contador_letras += 1
#                 valido = True
#             elif cadena[i] == " " or cadena[i] == "":
#                 print ("No hay datos ingresados. Por favor, ingrese una cadena")
#                 cadena = input("Inserte cadena: ")
#                 valido = False
#                 break
#             else: 
#                 print ("El dato ingresado es erroneo. Por favor, ingrese una cadena")
#                 cadena = input("Inserte cadena: ")
#                 valido = False
#                 break
                
#         if contador_letras > 1:
#             return cadena

# print(validar_str())



def validar_str(mensaje):
    bandera = False
    cadena = input(mensaje)
    
    while not bandera:
        valido = False
        contador_letras = 0

          # 💡 Si la cadena está vacía (presionaste Enter sin escribir nada)
        if cadena == "":
            print("No hay datos ingresados. Por favor, ingrese una cadena")
            cadena = input(mensaje)
            continue  # vuelve a pedir sin entrar al for


        for i in range(len(cadena)):
            if cadena[i] >= "a" and cadena[i]<= "z" or cadena[i] >= "A" and cadena[i] <= "Z" or cadena[i] == "ñ":
                contador_letras += 1
                valido = True
            elif cadena[i] == " " or cadena[i] == "":
                print ("No hay datos ingresados. Por favor, ingrese una cadena")
                cadena = input(mensaje)
                valido = False
                break
            else: 
                print ("El dato ingresado es erroneo. Por favor, ingrese una cadena")
                cadena = input(mensaje)
                valido = False
                break
                
        if contador_letras > 1:
            return cadena

# print(validar_str())