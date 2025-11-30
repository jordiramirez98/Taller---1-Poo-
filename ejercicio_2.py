def pasajes(dia1,dia2,dia3,dia4,dia5,dia6):
    return dia1+dia2+dia3+dia4+dia5+dia6
print(f"Sus pasajes gastados los ultimso sesi dias son de: {pasajes(2400,2500,2600,2700,2300,4600)}")

def pasajes(lista_dias):
    return sum(lista_dias)
# Lista con los valores de los pasajes de los 6 días
gastos = [2400, 2500, 2600, 2700, 2300, 4600]
print(f"Sus pasajes gastados los últimos seis días son de: {pasajes(gastos)}")