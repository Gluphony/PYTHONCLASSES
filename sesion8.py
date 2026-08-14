try: 
    numero= float(input("Ingrese un número: "))
    resultado = 10 / numero
    print(f"El resultado de dividir 10 entre {numero} es: {resultado}")
except ValueError:
    print("Error: Debe ingresar un número válido.")
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")
else :
    print("La operación se realizó correctamente.")
finally:
    print("Fin del programa.")

    entrada = input("Ingrese un número: ")

if entrada.isdigit():

    edad = int(entrada)

    if edad >= 18:

        print("Acceso Concedido: Eres mayor de edad.")

    else:

        print("Acceso Denegado: Eres menor de edad.")

else: 

    print("Error: por favor ingrese un número positivo")