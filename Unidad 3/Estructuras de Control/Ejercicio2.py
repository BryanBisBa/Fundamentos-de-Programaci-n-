# Programa para calcular el descuento de una tienda 

monto = float(input("Ingresa el monto de tu compra: "))

if monto >= 1000: 
    descuento = monto * 0.10 
else: 
    descuento = 0 

total = monto - descuento 

print("Monto de compra: $", monto)
print("Descuento: $", descuento)
print("Total a pagar: $", total)
