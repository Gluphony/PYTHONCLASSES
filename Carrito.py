compra = float(input("Ingrese el monto de la compra: "))
if compra > 5000:
    descuento = compra * 0.20
elif compra > 3000:
        descuento = compra * 0.15
elif compra > 1000:
      descuento = compra * 0.10
else:
      descuento = 0

      total = compra  - descuento
      print("Costo total: " + compra)
      print("El descuento aplicado es: ", descuento)
      print("El total a pagar despues del descuento: ", total)