notas = {}

while True:
    nombre = input("Nombre:(o escribe 'fin' para terminar):")
    if nombre.lower() == "fin":
        break
    nota = float(input("Nota: "))
    notas[nombre] = nota
print(notas)