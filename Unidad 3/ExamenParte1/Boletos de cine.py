
from abc import ABC, abstractmethod

class Boleto(ABC):
    def __init__(self, pelicula):
        self.pelicula = pelicula

    @abstractmethod
    def precio(self):
        pass


class General(Boleto):
    def precio(self):
        return 80


class Estudiante(Boleto):
    def precio(self):
        return 50


class VIP(Boleto):
    def precio(self):
        return 150


boleto1 = General("Avengers")
boleto2 = Estudiante("Avengers")
boleto3 = VIP("Avengers")

print("Boleto general: $", boleto1.precio())
print("Boleto estudiante: $", boleto2.precio())
print("Boleto VIP: $", boleto3.precio())

total = boleto1.precio() + boleto2.precio() + boleto3.precio()

print("Total de la compra: $", total)

try:
    boleto4 = Boleto("Avengers")
except TypeError:
    print("No se puede crear un boleto sin tipo")
