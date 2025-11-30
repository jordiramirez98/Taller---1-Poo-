def calcular_total(subtotal, iva):
    return (subtotal*iva)+subtotal
print(f"este es su valor total a pagar: {calcular_total(200,0.19)}")