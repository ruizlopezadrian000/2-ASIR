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

class EquipoRescate:
    def __init__(self, material="arnés"):
        self.material = material

    def describir_equipo(self):
        print(f"Equipo: {self.material}")

    def comprobar_equipo(self):
        print("Equipo preparado para el rescate.")

class PerroRescate(Perro):
    def __init__(self, nombre, edad, especialidad):
        super().__init__(nombre, edad)
        self.especialidad = especialidad
        self.equipo = EquipoRescate()

    def rescatar(self):
        print(f"{self.nombre} busca ayuda")
        self.energia = max(0, self.energia - 20)

    def jugar(self):
        self.energia = max(0, self.energia - 5)