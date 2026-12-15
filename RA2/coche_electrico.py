from coche import Coche


class Bateria:

    def __init__(self, capacidad=60):
        self.capacidad = capacidad

    def describir_bateria(self):
        print("La batería tiene una capacidad de", self.capacidad, "kWh")


class CocheElectrico(Coche):

    def __init__(self, marca, modelo, autonomia):
        super().__init__(marca, modelo)
        self.autonomia = autonomia
        self.bateria = Bateria()

    def mostrar_autonomia(self):
        print("Autonomía:", self.autonomia, "km")

    def arrancar(self):
        print("El coche eléctrico ha arrancado en silencio")