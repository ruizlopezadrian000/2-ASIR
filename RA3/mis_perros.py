from perro import Perro
mi_perro = Perro("Toby", 5)
print(mi_perro.nombre)
mi_perro.horas_entrenamiento = 23
mi_perro.consultar_entrenamiento()
# Salida:
# Toby
# Horas: 23