inventario = {}
contador = 0
while contador < 3:
    tipo = input("Introduce el tipo de equipo: ")
    cantidad = int(input("Introduce la cantidad: "))
    inventario[tipo] = cantidad
    contador += 1
print("Inventario final:")
print(inventario)