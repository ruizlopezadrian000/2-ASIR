class Coche:

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.kilometros = 0

    def describir_coche(self):
        print(self.marca, self.modelo)

    def consultar_kilometros(self):
        print("Kilómetros:", self.kilometros)

    def actualizar_kilometros(self, km):
        if km >= self.kilometros:
            self.kilometros = km
        else:
            print("No se pueden reducir los kilómetros")

    def incrementar_kilometros(self, km):
        if km >= 0:
            self.kilometros += km

    def arrancar(self):
        print("El coche ha arrancado")