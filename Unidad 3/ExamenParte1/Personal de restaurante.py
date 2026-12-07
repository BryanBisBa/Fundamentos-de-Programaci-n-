
class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def presentarse(self):
        print("Soy", self.nombre, "y mi sueldo es $", self.sueldo)


class Cocinero(Empleado):
    def __init__(self, nombre, sueldo, especialidad):
        super().__init__(nombre, sueldo)
        self.especialidad = especialidad

    def cocinar(self):
        print(self.nombre, "prepara", self.especialidad)


class Cajero(Empleado):
    def __init__(self, nombre, sueldo, numero_caja):
        super().__init__(nombre, sueldo)
        self.numero_caja = numero_caja

    def cobrar(self, monto):
        print(self.nombre, "cobró $", monto)


cocinero1 = Cocinero("Luis", 8000, "chilaquiles")
cajero1 = Cajero("Pedro", 7500, 2)

cocinero1.presentarse()
cocinero1.cocinar()

cajero1.presentarse()
cajero1.cobrar(250)
