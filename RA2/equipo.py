class Equipo:

    def __init__(self, nombre, estado):
        self.nombre = nombre
        self.estado = estado

    def mostrar_datos(self):
        print("Nombre:", self.nombre, "| Estado:", self.estado)

    def comprobar_disponibilidad(self):
        if self.estado == "disponible":
            print("Equipo disponible para préstamo")
        else:
            print("Equipo no disponible")
