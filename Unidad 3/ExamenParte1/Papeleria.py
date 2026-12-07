
class Producto:
    def __init__(self, nombre, precio, piezas):
        self.nombre = nombre
        self.precio = precio
        self.piezas = piezas

    def mostrar(self):
        print(self.nombre, ": $", self.precio,
              ", quedan", self.piezas)

    def vender(self, cantidad):
        if self.piezas >= cantidad:
            total = self.precio * cantidad
            self.piezas = self.piezas - cantidad
            print("Total de venta: $", total)
        else:
            print("No hay suficientes")


cuadernos = Producto("Cuadernos", 45, 10)
plumas = Producto("Plumas", 12, 3)

cuadernos.vender(4)
plumas.vender(5)

cuadernos.mostrar()
plumas.mostrar()

