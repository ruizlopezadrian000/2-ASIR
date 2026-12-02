class Dog:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.energia = 100

    def jugar(self):
        self.energia = max(0, self.energia - 10)


class PerroRescate(Dog):
    def __init__(self, nombre, edad, especialidad):
        super().__init__(nombre, edad)
        self.especialidad = especialidad

    def rescatar(self):
        print(f"{self.nombre} busca ayuda")
        self.energia = max(0, self.energia - 20)

    def jugar(self):
        super().jugar()
        print(f"{self.nombre} ha entrenado")


perro1 = PerroRescate("Luna", 3, "montaña")
print(perro1.nombre)
print(perro1.edad)
print(perro1.energia)
print(perro1.especialidad)

perro2 = Dog("Toby", 5)
print(perro2.energia)

perro1.rescatar()
perro1.jugar()
perro2.jugar()
print("Energía final Luna:", perro1.energia)
print("Energía final Toby:", perro2.energia)