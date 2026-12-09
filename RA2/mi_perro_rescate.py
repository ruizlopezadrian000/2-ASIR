from perro import PerroRescate
perro1 = PerroRescate("Luna", 3, "montaña")
print(perro1.nombre)
perro1.equipo.describir_equipo()
perro1.equipo.comprobar_equipo()
perro1.rescatar()
print(perro1.energia) # 80