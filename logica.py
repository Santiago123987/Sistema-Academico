ESTUDIANTES = {
    "123": "Gabriel Rodríguez",
    "456": "Elena Luna",
    "789": "Carlos Pérez",
    "101": "Ana García",
    "202": "Luis Morales"
}

ASIGNATURAS = [
    "Lógica Computacional",
    "Introducción a la Ingeniería de Datos",
    "Cálculo Diferencial",
    "Álgebra Lineal"
]

def buscar_estudiante(documento):
    return ESTUDIANTES.get(documento, None)

def validar_nota(valor):
    try:
        nota = float(valor)
        return 0 <= nota <= 5
    except ValueError:
        return False

def validar_asistencia(valor):
    try:
        asistencia = float(valor)
        return 0 <= asistencia <= 100
    except ValueError:
        return False

def calcular_estado(notas, asistencia):
    promedio = sum/(notas) / len(notas)

    if asistencia < 80:
        return promedio, "Reprobó por inasistencia", "red"
    elif promedio >= 3.0:
        return promedio, "Aprobado", "green"
    else:
        return promedio, "Reprobó por nota", "red"
    