class Libro:
    def __init__(self, nombre, autor, anio):
        self.nombre = nombre
        self.autor = autor
        self.anio = anio
class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = []  # lista de libros

    # Método para agregar libros
    def agregar_libro(self, libro):
        self.libros.append(libro)
    # Método para buscar libro por nombre
    def buscar_libro(self, nombre_buscar):
        for libro in self.libros:
            if libro.nombre == nombre_buscar:
                return True
        return False

    # Método para mostrar libros
    def mostrar_libros(self):
        print("Biblioteca:", self.nombre)
        for libro in self.libros:
            print("-", libro.nombre)


# Crear bibliotecas
biblio1 = Biblioteca("Central")
biblio2 = Biblioteca("Zona Sur")

# Crear libros
libro1 = Libro("Python Basico", "Juan Perez", 2020)
libro2 = Libro("Aprende Java", "Maria Lopez", 2019)
libro3 = Libro("C++ Facil", "Carlos Ruiz", 2018)
libro4 = Libro("Estructuras de Datos", "Ana Torres", 2021)

# Agregar libros a cada biblioteca
biblio1.agregar_libro(libro1)
biblio1.agregar_libro(libro2)

biblio2.agregar_libro(libro3)
biblio2.agregar_libro(libro4)

# Buscar libros
print("Buscar 'Python Basico' en Central:", biblio1.buscar_libro("Python Basico"))
print("Buscar 'C++ Facil' en Central:", biblio1.buscar_libro("C++ Facil"))

# Mostrar libros
biblio1.mostrar_libros()
biblio2.mostrar_libros()

# Comparar bibliotecas
if len(biblio1.libros) > len(biblio2.libros):
    print("La biblioteca con más libros es:", biblio1.nombre)
elif len(biblio2.libros) > len(biblio1.libros):
    print("La biblioteca con más libros es:", biblio2.nombre)
else:
    print("Ambas bibliotecas tienen la misma cantidad de libros")