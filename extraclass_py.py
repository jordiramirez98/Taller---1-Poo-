## >Llamar un mensaje cada que se requiera

def llamada(mensaje):
    print("Cordial saludo")
    print("Bienvenido")
    print(mensaje)

opcion = int(input("Ingrese una opción... Entre 1 y 3: "))

if opcion == 1:
    llamada('Elegiste la opción 1')
elif opcion == 2:
    llamada('Elegiste la opción 2')
elif opcion == 3:
    llamada('Elegiste la opción 3')
else:
    print('La opción no es correcta')



