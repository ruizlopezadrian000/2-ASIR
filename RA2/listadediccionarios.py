estudiantes = [
{"nombre": "Ana", "edad": 20, "nota": 8},
{"nombre": "Luis", "edad": 22, "nota": 7},
{"nombre": "Marta", "edad": 21, "nota": 9}
]

print(estudiantes[0]["nombre"])
print(estudiantes[0])
print(estudiantes[0]["nombre"])
print(estudiantes[2]["nota"])

for estudiante in estudiantes:
    if estudiante["nota"] >= 8:
        print("Destaca:", estudiante["nombre"])

estudiantes[1]["nota"] = 8
estudiantes.append({
"nombre": "Pablo", "edad": 19, "nota": 6
})
print(estudiantes[-1]["nombre"])

for estudiante in estudiantes:
    print(estudiante["nombre"], estudiante["nota"])
for estudiante in estudiantes:
    if estudiante["nota"] >= 8:
        print("Destaca:", estudiante["nombre"])