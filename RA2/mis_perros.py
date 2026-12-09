from perro import Perro
mi_perro = Perro("Toby", 5)
print(mi_perro.nombre)
mi_perro.horas_entrenamiento = 23
mi_perro.consultar_entrenamiento()
# Salida:
# Toby
# Horas: 23
from perro import Perro, PerroRescate
perro2 = Perro("Toby", 5)
print(perro2.nombre)
perro1 = PerroRescate("Luna", 3, "montaña")
print(perro1.nombre)
# Toby
# Luna