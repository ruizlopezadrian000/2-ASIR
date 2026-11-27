talleres = {
    "Python": ["Ana", "Luis"],
    "Robótica": ["Marta", "Pablo"],
    "Diseño": ["Eva"],
}
print("Participantes de Python:", talleres["Python"])
print("Primer participante de Robótica:", talleres["Robótica"][0])
talleres["Python"].append("Sara")
talleres["Robótica"].remove("Pablo")
print("Talleres y participantes:")
for taller, participantes in talleres.items():
    print(taller)
    for participante in participantes:
        print(f"  - {participante}")