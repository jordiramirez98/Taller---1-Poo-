def saldo_final_inventario(saldo_inical_mes, cantidades_compradas,cantidades_vendidas,cantidad_de_baja):
    return (saldo_inical_mes+cantidades_compradas) - (cantidades_vendidas+cantidad_de_baja)
print(f"{saldo_final_inventario(500,70,350,60)}")