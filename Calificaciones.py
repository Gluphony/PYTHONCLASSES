# Sistema de Clasificación Académica
print("========================================")
print("  SISTEMA DE CLASIFICACIÓN ACADÉMICA")
print("========================================\n")

# Solicitar datos
nombre_estudiante = input("Ingrese el nombre del estudiante: ")
carrera = input("Ingrese la carrera: ")

# Solicitar tres notas
nota1 = float(input("Ingrese la nota parcial 1: "))
nota2 = float(input("Ingrese la nota parcial 2: "))
nota3 = float(input("Ingrese la nota parcial 3: "))

# Calcular promedio
promedio = (nota1 + nota2 + nota3) / 3

# Clasificar resultado
if promedio >= 90:
    clasificacion = "Excelente"
elif promedio >= 80:
    clasificacion = "Muy Bueno"
elif promedio >= 70:
    clasificacion = "Bueno"
elif promedio >= 60:
    clasificacion = "Regular"
else:
    clasificacion = "Reprobado"

# Mostrar reporte
print("\n========================================")
print("           REPORTE ACADÉMICO")
print("========================================\n")
print(f"Nombre del estudiante: {nombre_estudiante}")
print(f"Carrera: {carrera}")
print(f"Promedio: {promedio:.2f}")
print(f"Clasificación: {clasificacion}")
print("\n========================================")