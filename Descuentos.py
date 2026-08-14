Edad = int(input("Ingrese la edad del cliente: ")) 
Monto = float(input("Ingrese el monto de la compra: "))

if Edad > 65 and Monto > 100:
    descuento = Monto * 0.20
    total = Monto - descuento
    print("Se aplicó un descuento del 20%. Total a pagar:", total)
elif Monto > 100:
    descuento = Monto * 0.10
    total = Monto - descuento
    print("Se aplicó un descuento del 10%. Total a pagar:", total)
else:
    print("No se aplicó ningún descuento. Total a pagar:", Monto)
