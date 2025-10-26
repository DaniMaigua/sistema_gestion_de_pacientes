from utilidades.cargar_pacientes import (  crear_matriz, 
                                cargar_matriz, 
                                buscar_por_historia_clinica, 
                                ordenar_pacientes_por_HC,
                                promedio_dias_internacion_pacientes,
                                eliminar_paciente,
                                lista_vacia)

from utilidades.funciones_mostrar import (  mostrar_pacientes,
                                            mostrar_pacientes_mas_dias_internacion,
                                            mostrar_pacientes_menos_dias_internacion,
                                            mostrar_pacientes_mas_5_dias_internacion)


lista_pacientes = []
bandera = False

while not bandera:
    print("""
            Bienvenido a Clinica LA FUERZA - MENÚ
            1. Cargar Pacientes
            2. Mostrar todos los pacientes
            3. Buscar pacientes por número de historia clínica
            4. Ordenar pacientes por número de historia clínica
            5. Mostrar pacientes con más días de internación
            6. Mostrar pacientes con menos días de internación
            7. Cantidad de pacientes con más de 5 días de internación
            8. Promedio de días de internación de todos los pacientes
            9. Eliminar paciente
            10. Salir
    """)
    opcion = int(input("Ingrese la opción deseada: "))
    #siempre castear a int, para que sirva el case
    
    match opcion:
        case 1:
            lista = crear_matriz()
            lista_pacientes = cargar_matriz(lista)
            
        case 2:
            if lista_vacia(lista_pacientes):
                continue

            print(mostrar_pacientes(lista_pacientes))

        case 3:
            if lista_vacia(lista_pacientes):
                continue

            print(buscar_por_historia_clinica(lista_pacientes))

        case 4:
            if lista_vacia(lista_pacientes):
                continue

            print(ordenar_pacientes_por_HC(lista_pacientes))

        case 5:
            if lista_vacia(lista_pacientes):
                continue

            print(mostrar_pacientes_mas_dias_internacion(lista_pacientes))

        case 6:
            if lista_vacia(lista_pacientes):
                continue

            print(mostrar_pacientes_menos_dias_internacion(lista_pacientes))

        case 7:
            if lista_vacia(lista_pacientes):
                continue

            print(mostrar_pacientes_mas_5_dias_internacion(lista_pacientes))

        case 8:
            if lista_vacia(lista_pacientes):
                continue

            print(promedio_dias_internacion_pacientes(lista_pacientes))

        case 9:
            if lista_vacia(lista_pacientes):
                continue

            print(eliminar_paciente(lista_pacientes))
            
        case 10:
            print("Gestión finalizada.")
            break
        case _:
            print("Opción Inválida. Seleccione una opción del menú")
            