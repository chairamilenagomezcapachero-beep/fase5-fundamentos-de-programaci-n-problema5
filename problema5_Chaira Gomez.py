# ======================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# FUNDAMENTOS DE PROGRAMACION - 213022
# FASE 5 - EVALUACION FINAL POA
# Problema 5: Horas trabajadas por equipo
# Estudiante: Chaira Milena Gomez Capachero
# Cedula: 1073976357
# Edad: 20
# Grupo: 213022_254
# Programa: ECBTI
# Centro: Turbo
# ======================================================

# --- 1. CONSTANTES - RUBRICA ---
LIMITE_HORAS = 40
DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

# --- 2. ARREGLO BIDIMENSIONAL / MATRIZ - RUBRICA ---
# [Nombre del recurso, Lunes, Martes, Miercoles, Jueves, Viernes]
matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 9],
    ["Sofia", 7, 8, 7, 8, 6],
    ["Luis", 8, 9, 9, 8, 8]
]

# --- 3. MODULO / FUNCION - RUBRICA ---
def calcular_jornada(recurso):
    # Variables locales
    nombre = recurso[0]
    total_horas = 0

    # Estructura repetitiva FOR - RUBRICA
    for i in range(1, 6):
        total_horas = total_horas + recurso[i]

    # Estructura de control IF-ELSE - RUBRICA
    # Logica de negocio del problema
    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return nombre, total_horas, clasificacion

# --- 4. PROCEDIMIENTO QUE MUESTRA EL REPORTE - RUBRICA ---
def mostrar_reporte(matriz):
    # Variables para el resumen
    total_equipo = 0
    contador_sobretiempo = 0
    mayor_horas = 0
    recurso_mayor = ""

    print("=" * 55)
    print("REPORTE SEMANAL DE HORAS - EQUIPO")
    print("Estudiante: Chaira Milena Gomez Capachero - Grupo 213022_254")
    print("=" * 55)

    # Recorrido de la matriz con FOR
    for recurso in matriz:
        nombre, total, clasificacion = calcular_jornada(recurso)
        print(f"Recurso: {nombre} | Total horas semanales: {total} | Jornada: {clasificacion}")

        # Acumuladores con variables
        total_equipo = total_equipo + total

        if clasificacion == "Sobretiempo":
            contador_sobretiempo = contador_sobretiempo + 1

        if total > mayor_horas:
            mayor_horas = total
            recurso_mayor = nombre

    # Salida final
    promedio = total_equipo / len(matriz)
    print("-" * 55)
    print(f"Total horas equipo: {total_equipo}")
    print(f"Promedio horas por recurso: {promedio}")
    print(f"Recursos en Sobretiempo: {contador_sobretiempo}")
    print(f"Recurso con mas horas: {recurso_mayor} con {mayor_horas} horas")
    print("=" * 55)

# --- 5. PROGRAMA PRINCIPAL ---
def main():
    mostrar_reporte(matriz)

main()