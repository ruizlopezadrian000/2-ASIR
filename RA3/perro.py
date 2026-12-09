class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.energia = 100
        self.horas_entrenamiento = 0

    def sentarse(self):
        print(f"{self.nombre} se ha sentado.")

    def jugar(self):
        self.energia = max(0, self.energia - 10)

    def consultar_entrenamiento(self):
        print(f"Horas: {self.horas_entrenamiento}")

    def actualizar_entrenamiento(self, horas):
        if horas >= self.horas_entrenamiento:
            self.horas_entrenamiento = horas
        else:
            print("No se pueden reducir las horas.")

    def incrementar_entrenamiento(self, horas):
        if horas >= 0:
            self.horas_entrenamiento += horas