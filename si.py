
from datetime import date
import time
import math
ventas_medellin= float(input("ingrese el valor de ventas de medellin: ")) 
ventas_cali= float(input("ingrese el valor de ventas de cali: ")) 
ventas_bogota= float(input("ingrese el valor de ventas de bogota: ")) 

total_ventas= ventas_medellin+ventas_cali+ventas_bogota

promedio_ventas= (total_ventas)/3

print(f"la suma total es {total_ventas} y el promedio es de {promedio_ventas}")


if ventas_medellin > ventas_cali and ventas_bogota:
    print(ventas_medellin) 
    fecha_catual= date.today()
    print(fecha_catual)
elif ventas_cali> ventas_bogota and ventas_medellin:
    print(ventas_cali)
else:
    print(ventas_bogota) 

fecha_catual= date.today()
print(f"Y la fecha actual es {fecha_catual}")