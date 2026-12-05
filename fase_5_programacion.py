
# Fase 5 - Evaluación Final POA
# Problema 5 - Clasificación de jornadas laborales
# Mayruth Sofia Hidalgo Acosta

# Matriz de trabajadores y horas trabajadas
trabajadores = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Marta", 7, 7, 7, 7, 7],
    ["Carlos", 8, 9, 8, 9, 8]
]

# Límite de horas laborales semanales
LIMITE_HORAS = 40


# Función para calcular y clasificar la jornada laboral
def calcular_jornada(horas):
    total = sum(horas)

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion
print("INFORME DE JORNADAS LABORALES")
print("-" * 40)
# Recorrer la matriz de trabajadores
for trabajador in trabajadores:
    nombre = trabajador[0]
    horas = trabajador[1:]

    total, clasificacion = calcular_jornada(horas)
    print(f"Trabajador: {nombre}")
    print(f"Horas semanales: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 40)
