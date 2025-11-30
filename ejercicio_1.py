def suma_num(num1,num2,num3):
    return num1+num2+num3
print(suma_num(float(input("Ingrese su primer numero: ")),   
float(input("Ingrese su segundo numero: ")),
float(input("Ingrese su tercer numero: "))))

numeros = []  # Lista vacía para guardar los tres números

while len(numeros) < 3:
    n = float(input(f"Ingrese el número {len(numeros)+1}: "))
    numeros.append(n)

resultado = suma_num(numeros[0], numeros[1], numeros[2])
print("La suma es:", resultado)