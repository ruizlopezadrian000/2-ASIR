inventario = {}
contador = 0
while contador < 3:
    equipo = input("Introduce el tipo de equipo: ")
    cantidad = int(input("Introduce la cantidad: "))
    inventario[equipo] = cantidad
    contador += 1
print(inventario)