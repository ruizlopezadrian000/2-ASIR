from usuario import Usuario

ana = Usuario("Ana", "admin")
luis = Usuario("Luis", "alumno")

ana.mostrar_datos()
ana.comprobar_privilegios()

luis.mostrar_datos()
luis.comprobar_privilegios()