def sumar(numero1, numero2):

    return numero1 + numero2    

def restar(numero1, numero2):

    return numero1 - numero2

def multiplicar(numero1, numero2):

    return numero1 * numero2

def dividir(numero1, numero2):

    if numero2 == 0:

        return "Error: No se puede dividir entre cero."

    else:

        return numero1 / numero2

opcion = 0

while opcion != 5:

    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    
    opcion = (input("Ingrese una opción: "))

    if not opcion.isdigit():

        print("Debe ingresar un número del 1 al 5.")

        continue

    

    opcion = int(opcion)

    if opcion == 1: 

    

       numero1 = float(input("Ingrese el primer número: "))

       numero2 = float(input("Ingrese el segundo número: "))

       resultado = sumar(numero1, numero2)

       print("El resultado de la suma es:", resultado)

    elif opcion == 2:

       numero1 = float(input("Ingrese el primer número: "))

       numero2 = float(input("Ingrese el segundo número: "))

       resultado = restar(numero1, numero2)

       print("El resultado de la resta es:", resultado)

    elif opcion == 3:

        numero1 = float(input("Ingrese el primer número: "))

        numero2 = float(input("Ingrese el segundo número: "))

        resultado = multiplicar(numero1, numero2)

        print("El resultado de la multiplicación es:", resultado)

    elif opcion == 4:

        numero1 = float(input("Ingrese el primer número: "))

        numero2 = float(input("Ingrese el segundo número: "))

        resultado = dividir(numero1, numero2)

        print("El resultado de la división es:", resultado)

    elif opcion == 5:

        print("Saliendo del programa...")

    else:   

        print("Opción inválida. Por favor, ingrese un número del 1 al 5.")