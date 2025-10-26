def mostrar_pacientes(matriz):
    # pacientes = [] error porque no quiero crear una lista, solo printearla
    pacientes = ""
    for i in range (len(matriz)):
        pacientes += f"""Paciente {i+1}: 
            HC Nº: {matriz[i][0]}
            Nombre: {matriz[i][1]}
            Edad: {matriz[i][2]}
            Diagnóstico: {matriz[i][3]}
            Días de internación: {matriz[i][4]}
        ----------------------------------------------
        """
    return pacientes


# 5. Mostrar pacientes con más días de internación
def mostrar_pacientes_mas_dias_internacion(matriz):
    mas_dias_internacion = -9999
    for i in range(len(matriz)):
        if matriz[i][4] > mas_dias_internacion:
            mas_dias_internacion = matriz[i][4]
            historia_clinica_paciente_mas_dias_internacion = matriz[i][0]
            nombre_paciente_mas_dias_internacion = matriz[i][1]
    return f"""El paciente con más días de internación es: 
            HC nº: {historia_clinica_paciente_mas_dias_internacion}
            Nombre: {nombre_paciente_mas_dias_internacion}"""


# 6. Mostrar pacientes con menos días de internación
def mostrar_pacientes_menos_dias_internacion(matriz):
    menos_dias_internacion = 9999
    for i in range(len(matriz)):
        if matriz[i][4] < menos_dias_internacion:
            menos_dias_internacion = matriz[i][4]
            historia_clinica_paciente_menos_dias_internacion = matriz[i][0]
            nombre_paciente_menos_dias_internacion = matriz[i][1]
    return f"""El paciente con menos días de internación es: 
            HC nº: {historia_clinica_paciente_menos_dias_internacion}
            Nombre: {nombre_paciente_menos_dias_internacion}"""

# 7. Cantidad de pacientes con más de 5 días de internación
def mostrar_pacientes_mas_5_dias_internacion(matriz):
    pacientes_mas_5_dias_de_internacion = []
    for i in range(len(matriz)):
        if matriz[i][4] > 5:
            pacientes_mas_5_dias_de_internacion += matriz[i]
        else:
            pacientes_mas_5_dias_de_internacion = "No hay pacientes con más de 5 días de internación"
    return f"""Pacientes con más de 5 días de internación:
            Listado: {pacientes_mas_5_dias_de_internacion}"""