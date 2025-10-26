from utilidades.validaciones import validar_int, validar_str
#  Cargar pacientes: 
# ● Permitir al usuario ingresar los datos de los pacientes, almacenando la información en una 
# lista anidada (arreglo bidimensional), como se muestra en la imagen de arriba. La cantidad de 
# pacientes a ingresar debe ser determinada por el usuario. 

# ● Número de historia clínica (un número entero). 
# ● Nombre del paciente (una cadena de texto). 
# ● Edad del paciente (un número entero). 
# ● Diagnóstico (una cadena de texto). 
# ● Cantidad de días de internación (un número entero). 

def crear_matriz()->list:
    """
    """
    matriz = []
    cantidad_pacientes = validar_int("Cuantos pacientes desea cargar?: ")
    for i in range(cantidad_pacientes):
        fila = [0]* 5
        matriz += [fila]
    return matriz



def cargar_matriz(matriz):
    """_summary_

    Args:
        matriz (_type_): _description_
    """
    # matriz = cargar_matriz()
    for i in range(len(matriz)):
        numero_historia_clinica = validar_int("Ingrese numero de historia clinica: ")
        nombre_paciente = validar_str("Ingrese nombre del paciente: ")
        edad_paciente = validar_int("Ingrese edad del paciente: ")
        diagnostico_paciente = validar_str("Ingrese diagnóstico del paciente: ")
        dias_internacion_paciente = validar_int("Ingrese días de internación del paciente: ")

        # solo asignacion, NO += 
        matriz [i][0] = numero_historia_clinica
        matriz [i][1] = nombre_paciente
        matriz [i][2] = edad_paciente
        matriz [i][3] = diagnostico_paciente
        matriz [i][4] = dias_internacion_paciente

    return matriz



def buscar_por_historia_clinica(matriz):
    buscar_numero_historia_clinica = validar_int("Ingrese numero de HC: ")
    paciente_encontrado = ""
    for i in range (len(matriz)):
        if matriz[i][0] == buscar_numero_historia_clinica:
            paciente_encontrado += f"""Paciente Encontrado: 
            HC Nº: {matriz[i][0]}
            Nombre: {matriz[i][1]}
            Edad: {matriz[i][2]}
            Diagnóstico: {matriz[i][3]}
            Días de internación: {matriz[i][4]}
            """
            return paciente_encontrado
            break 
    return "No encontramos paciente bajo ese Nº de HC"
    # if paciente_encontrado != "":
    #     return paciente_encontrado
    # else:
    #     return "No encontramos paciente bajo ese Nº de HC"
    


# 4. Ordenar pacientes por número de historia clínica
def ordenar_pacientes_por_HC(matriz):
    n = len(matriz)
    for i in range (n - 1):
        for j in range (n - 1 - i):
            if matriz[j][0] > matriz[j + 1][0]:
                aux = [matriz[j][0]]
                [matriz[j][0]] = [matriz[j + 1][0]]
                [matriz[j + 1][0]] = aux
    return matriz


# 8. Promedio de días de internación de todos los pacientes
def promedio_dias_internacion_pacientes(matriz):
    pacientes = len(matriz)
    total_dias_internacion = 0
    for i in range(pacientes):
        total_dias_internacion += matriz[i][4]
    
    promedio_dias = total_dias_internacion / pacientes
    return f" Promedio días de intenación por paciente: {promedio_dias}"

# 9. Eliminar paciente

def eliminar_paciente(matriz):
    """_summary_
    Eliminar ultimo paciente de la lista
    """
    print(f"Se elimina al paciente {[matriz[:-1]]}")
    del [matriz[:-1]]
    # return matriz -> no hace falta devolver lista actual, para eso esta OPCION2

def lista_vacia(matriz):
    if matriz == []:
        print("No hay pacientes cargados en el sistema\nPuede cargarlos en el menú principal")
        return True
    return False
