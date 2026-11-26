notas = {}
contador = 0
while contador < 3:
    nombre = input("Nombre: ")
    nota = float(input("Nota: "))
    notas[nombre] = nota 
    contador += 1 
print(notas)