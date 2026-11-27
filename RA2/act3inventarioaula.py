inventario = {
    "P01": {"nombre": "Teclado", "stock": 8},
    "P02": {"nombre": "Ratón", "stock": 12},
    "P03": {"nombre": "Monitor", "stock": 4},
}
print("Nombre del producto P02:", inventario["P02"]["nombre"])
print("Stock del producto P03:", inventario["P03"]["stock"])
inventario["P01"]["stock"] = 10
inventario["P04"] = {"nombre": "Auriculares", "stock": 6}
print("Inventario completo")
for codigo, datos in inventario.items():
    print(f"Código: {codigo} Nombre: {datos['nombre']} Stock: {datos['stock']}")