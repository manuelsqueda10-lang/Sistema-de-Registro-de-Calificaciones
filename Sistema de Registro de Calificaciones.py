
# ============================================================
# Sistema de Registro de Calificaciones
# Descripcion: Programa para registrar y evaluar las
#              calificaciones de los estudiantes del grupo.
# ============================================================


# ------------------------------------------------------------
# CONSTANTES DEL PROGRAMA
# Aqui definimos los valores fijos que se usan en todo el codigo
# ------------------------------------------------------------
CALIFICACION_MINIMA = 6.0    # Calificacion minima para aprobar
NUMERO_ESTUDIANTES  = 15     # Total de alumnos a registrar

# ------------------------------------------------------------
# LISTAS PARA ALMACENAR LOS DATOS
# Cada lista guarda la informacion de todos los estudiantes
# ------------------------------------------------------------
nombres        = []
calificaciones = []

# ------------------------------------------------------------
# INGRESO DE DATOS
# Le pedimos al usuario el nombre y calificacion de cada alumno.
# Si la calificacion esta fuera de rango, la volvemos a pedir.
# ------------------------------------------------------------
print("=== Registro de calificaciones ===\n")

for i in range(NUMERO_ESTUDIANTES):
    print(f"--- Estudiante {i + 1} de {NUMERO_ESTUDIANTES} ---")

    # Capturamos el nombre (puede ser cualquier texto)
    nombre = input("Nombre: ")
    nombres.append(nombre)

    # Capturamos la calificacion y validamos que este en rango
    while True:
        calificacion = float(input("Calificacion (0.0 - 10.0): "))
        if calificacion >= 0.0 and calificacion <= 10.0:
            break
        else:
            print("  !! Calificacion invalida. Debe ser un numero entre 0.0 y 10.0.\n")

    calificaciones.append(calificacion)
    print()

# ------------------------------------------------------------
# CALCULO DEL PROMEDIO GENERAL
# Sumamos todas las calificaciones y dividimos entre el total
# ------------------------------------------------------------
suma_total = 0.0
for cal in calificaciones:
    suma_total += cal

promedio_grupo = suma_total / NUMERO_ESTUDIANTES

# ------------------------------------------------------------
# CONTEO DE APROBADOS Y REPROBADOS
# Recorremos la lista y comparamos contra la constante minima
# ------------------------------------------------------------
total_aprobados  = 0
total_reprobados = 0

for cal in calificaciones:
    if cal >= CALIFICACION_MINIMA:
        total_aprobados += 1
    else:
        total_reprobados += 1

# ------------------------------------------------------------
# BUSQUEDA DEL MEJOR Y PEOR ESTUDIANTE
# Usamos logica propia, sin las funciones max() ni min()
# Guardamos el indice del mejor y peor para acceder al nombre
# ------------------------------------------------------------
indice_mejor = 0
indice_peor  = 0

for i in range(1, NUMERO_ESTUDIANTES):
    if calificaciones[i] > calificaciones[indice_mejor]:
        indice_mejor = i
    if calificaciones[i] < calificaciones[indice_peor]:
        indice_peor = i

# ------------------------------------------------------------
# CALCULO DEL PORCENTAJE DE APROBACION
# Se redondea a un decimal con round()
# ------------------------------------------------------------
porcentaje_aprobacion = round((total_aprobados / NUMERO_ESTUDIANTES) * 100, 1)

# ------------------------------------------------------------
# REPORTE FINAL
# Mostramos la tabla con toda la informacion del grupo
# ------------------------------------------------------------
print("\n=== Reporte Final ===\n")

# Encabezado de la tabla
print(f"{'Alumno':<22} {'Nota':<8} {'Estado':<12} {'Letra'}")
print("-" * 50)

# Recorremos las listas y generamos una fila por estudiante
for i in range(NUMERO_ESTUDIANTES):
    nombre_actual = nombres[i]
    cal_actual    = calificaciones[i]

    # Determinamos el estado del alumno
    if cal_actual >= CALIFICACION_MINIMA:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    # Determinamos la letra segun la escala del curso
    if cal_actual >= 9.0:
        letra = "A"
    elif cal_actual >= 8.0:
        letra = "B"
    elif cal_actual >= 7.0:
        letra = "C"
    elif cal_actual >= CALIFICACION_MINIMA:
        letra = "D"
    else:
        letra = "F"

    # Imprimimos la fila con formato alineado
    print(f"{nombre_actual:<22} {cal_actual:<8.1f} {estado:<12} {letra}")

# Separador y resumen al pie de la tabla
print("-" * 50)
print(f"\nPromedio: {promedio_grupo:.2f}")
print(f"Aprobados: {total_aprobados} | Reprobados: {total_reprobados}")

# ------------------------------------------------------------
# MEJOR Y PEOR CALIFICACION DEL GRUPO
# Usamos los indices que encontramos antes para mostrar los datos
# ------------------------------------------------------------
mejor_nombre = nombres[indice_mejor]
mejor_nota   = calificaciones[indice_mejor]
peor_nombre  = nombres[indice_peor]
peor_nota    = calificaciones[indice_peor]

print(f"\nMejor calificacion: {mejor_nombre} con {mejor_nota}")
print(f"Peor calificacion:  {peor_nombre} con {peor_nota}")

# Mostramos el porcentaje de aprobacion con un decimal y el simbolo %
print(f"Porcentaje de aprobacion: {porcentaje_aprobacion}%")