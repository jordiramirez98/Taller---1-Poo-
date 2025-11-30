def nomina(salario_por_hora,cantidad_horas,deduciones_empelados, otras_deducciones, estado):   
    if estado==True:
        return (salario_por_hora*cantidad_horas)-(deduciones_empelados-otras_deducciones)
    else:
        print("el empleado es un vago hpta, osea no esta activo")
print(f"{nomina(10000,240,40000,0,False)}")