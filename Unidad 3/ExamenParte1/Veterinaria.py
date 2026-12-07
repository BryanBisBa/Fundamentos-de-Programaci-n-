
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print("Soy", self.nombre, ", un", self.especie, "de", self.edad, "años")

    def cumplir_anios(self):
        self.edad = self.edad + 1


# Crear dos mascotas
mascota1 = Mascota("Firulais", "perro", 4)
mascota2 = Mascota("Michi", "gato", 2)

# Una mascota cumple años
mascota1.cumplir_anios()

# Las dos mascotas se presentan
mascota1.presentarse()
mascota2.presentarse()
