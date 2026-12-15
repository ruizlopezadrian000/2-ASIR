class Usuario:
    def __init__(self, nombre, rol):
        self.nombre = nombre
        self.rol = rol

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre} | Rol: {self.rol}")

    def comprobar_privilegios(self):
        if self.rol == "admin":
            print("Permisos de administración")
        else:
            print("Usuario sin permisos de administración")