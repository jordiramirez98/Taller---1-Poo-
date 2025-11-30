def ganancia(costo_unitario,precio_venta,cantidad_vendida):
    return (precio_venta - costo_unitario)*cantidad_vendida
print(f"Sus ganancias fueron de: {ganancia(45,60,67)}")