from coche import Coche
from coche_electrico import CocheElectrico

seat = Coche("Seat", "Ibiza")
renault = CocheElectrico("Renault", "Zoe", 350)

seat.describir_coche()
renault.describir_coche()

seat.arrancar()
renault.arrancar()

renault.incrementar_kilometros(50)
renault.consultar_kilometros()

renault.bateria.describir_bateria()
renault.mostrar_autonomia()