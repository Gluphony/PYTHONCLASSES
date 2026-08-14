import math

# ==========================================
# FUNCIONES OBLIGATORIAS
# ==========================================

def sumar(a, b):
    """Devuelve la suma de los numeros"""
    return a + b

def restar(a, b):
    """Devuelve la resta de los numeros"""
    return a - b

def multiplicar(a, b):
    """Devuelve la multiplicación de los numeros"""
    return a * b

def dividir(a, b):
    """Devuelve la división validando que el divisor no sea cero."""
    if b == 0:
        return "Error: No se puede dividir entre cero."  #Validacion si se divide en 0
    return a / b

def potencia(base, exponente):
    """Calcula una potencia."""
    return base ** exponente

def raiz(numero):
    """Calcula la raíz cuadrada de un número."""
    if numero < 0:
        return "Error: No se puede calcular la raíz de un número negativo." #Validacion del numero cuando es raiz con numero negativo
    return math.sqrt(numero)

def area_circulo(radio):
    """Calcula el area de un círculo."""
    if radio < 0:
        return "Error: El radio no puede ser negativo." #Validacion para radio negativo
    return math.pi * (radio ** 2)

def promedio(n1, n2, n3):
    """Calcula el promedio de tres números."""
    return (n1 + n2 + n3) / 3

# ==========================================
# RETO DE PROGRAMADOR (3 Funciones Propias)
# ==========================================

def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""
    return (celsius * 9/5) + 32

def calcular_imc(peso, altura):
    """Calcula el Índice de Masa Corporal (IMC)."""
    if altura <= 0:
        return "Error: La altura debe ser mayor a cero."
    return peso / (altura ** 2)

def mayor_de_dos(a, b):
    """Determina el número mayor entre dos valores."""
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return "Ambos números son iguales."

# ==========================================
# PROGRAMA PRINCIPAL (Menú Interactivo)   INTERFAZ
# ==========================================

def mostrar_menu():
    print("\n" + "="*30)
    print("    BIBLIOTECA MATEMÁTICA")
    print("="*30)
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz Cuadrada")
    print("7. Área de un Círculo")
    print("8. Promedio de Tres Números")
    print("--- Reto de Programador ---")
    print("9. Convertir Celsius a Fahrenheit")
    print("10. Calcular Indice de Masa Corporal")
    print("11. Determinar el Mayor de Dos Números")
    print("12. Salir")
    print("="*30)

def ejecutar_programa():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-12): ")

        if opcion == '1':
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
            print(f"Resultado: {sumar(a, b)}")

        elif opcion == '2':
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
            print(f"Resultado: {restar(a, b)}")

        elif opcion == '3':
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
            print(f"Resultado: {multiplicar(a, b)}")

        elif opcion == '4':
            a = float(input("Ingrese el dividendo: "))
            b = float(input("Ingrese el divisor: "))
            print(f"Resultado: {dividir(a, b)}")

        elif opcion == '5':
            base = float(input("Ingrese la base: "))
            exponente = float(input("Ingrese el exponente: "))
            print(f"Resultado: {potencia(base, exponente)}")

        elif opcion == '6':
            numero = float(input("Ingrese el número: "))
            print(f"Resultado: {raiz(numero)}")

        elif opcion == '7':
            radio = float(input("Ingrese el radio del círculo: "))
            print(f"Resultado: {area_circulo(radio)}")

        elif opcion == '8':
            n1 = float(input("Ingrese el primer número: "))
            n2 = float(input("Ingrese el segundo número: "))
            n3 = float(input("Ingrese el tercer número: "))
            print(f"Resultado: {promedio(n1, n2, n3)}")

        elif opcion == '9':
            celsius = float(input("Ingrese los grados Celsius: "))
            print(f"Resultado: {celsius_a_fahrenheit(celsius)} °F")

        elif opcion == '10':
            peso = float(input("Ingrese el peso en kg: "))
            altura = float(input("Ingrese la altura en metros (ej. 1.75): "))
            print(f"Resultado IMC: {calcular_imc(peso, altura)}")

        elif opcion == '11':
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
            print(f"Resultado: {mayor_de_dos(a, b)}")

        elif opcion == '12':
            print("Saliendo de la Biblioteca Matemática. ¡Hasta pronto!")
            break
        
        else:
            print("Opción no válida. Por favor, seleccione un número del 1 al 12.")

# Iniciar el programa
if __name__ == "__main__":
    ejecutar_programa()