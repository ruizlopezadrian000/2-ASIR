class Dog:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.energia = 100

    def jugar(self):
        self.energia = max(0, self.energia - 10)

    def descansar(self):
        self.energia = min(100, self.energia + 10)

    def ladrar(self):
        print(f"{self.nombre}: ¡Guau!")

    def cumplir_anos(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tiene {self.edad} años.")

perro1 = Dog("Luna", 3)
perro2 = Dog("Toby", 5)
perro3 = Dog("Nala", 2)

protectora = [perro1, perro2, perro3]

perro1.jugar()
perro1.jugar()
perro1.ladrar()

perro2.jugar()
perro2.descansar()
perro2.ladrar()
perro2.cumplir_anos()

print("dfrfgfEstado actual de la protectora")
for perro in protectora:
    print(f"{perro.nombre} ({perro.edad} años) - Energía: {perro.energia}")