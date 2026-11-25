actividades = {
"Robotica": ["Ana", "Luis"],
"Deporte": ["Marta", "Luis"],
"Teatro": ["Pablo"]
}
print(actividades["Robotica"][0])
actividades["Robotica"].append("Carlos")
actividades["Musica"] = ["Laura", "Pedro"]

for actividad, participantes in actividades.items():
    print(f"Actividad: {actividad}")
    for participante in participantes:
        print(f"- {participante}")