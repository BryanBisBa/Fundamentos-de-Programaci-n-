
class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True


class Lector:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tiene_libro_prestado = False

    def pedir_prestado(self, libro):
        if self.tiene_libro_prestado:
            print(self.nombre, "ya tiene un libro prestado")

        elif not libro.disponible:
            print(libro.titulo, "no está disponible")

        else:
            libro.disponible = False
            self.tiene_libro_prestado = True
            print(self.nombre, "pidió prestado", libro.titulo)

    def devolver(self, libro):
        libro.disponible = True
        self.tiene_libro_prestado = False
        print(self.nombre, "devolvió", libro.titulo)


libro1 = Libro("Pedro Páramo", "Juan Rulfo")
libro2 = Libro("El Principito", "Antoine de Saint-Exupéry")

ana = Lector("Ana")
luis = Lector("Luis")

ana.pedir_prestado(libro1)
luis.pedir_prestado(libro1)
ana.pedir_prestado(libro2)
ana.devolver(libro1)
luis.pedir_prestado(libro1)
