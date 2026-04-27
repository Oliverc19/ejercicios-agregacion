class Animal:
    def __init__(self, nombre, edad, nombre_duenio):
        self.nombre = nombre
        self.edad = edad
        self.nombre_duenio = nombre_duenio
class Perro(Animal):
    def __init__(self, nombre, edad, nombre_duenio, requiere_bosal, ladra_fuerte):
        super().__init__(nombre, edad, nombre_duenio)
        self.requiere_bosal = requiere_bosal
        self.ladra_fuerte = ladra_fuerte
class Gato(Animal):
    def __init__(self, nombre, edad, nombre_duenio, caza_ratones, toma_leche):
        super().__init__(nombre, edad, nombre_duenio)
        self.caza_ratones = caza_ratones
        self.toma_leche = toma_leche
class CentroVeterinario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.perros = []
        self.gatos = []

    def agregar_perro(self, perro):
        self.perros.append(perro)

    def agregar_gato(self, gato):
        self.gatos.append(gato)

    # b) Ordenar perros
    def ordenar_perros(self):
        self.perros.sort(key=lambda p: (p.edad, p.nombre_duenio, p.nombre))

    # c) Ordenar gatos
    def ordenar_gatos(self):
        self.gatos.sort(key=lambda g: (not g.toma_leche, g.edad, g.nombre))

    def mostrar_animales(self):
        print("\nCentro:", self.nombre)

        print("Perros:")
        for p in self.perros:
            print(p.nombre, "-", p.edad, "-", p.nombre_duenio)

        print("Gatos:")
        for g in self.gatos:
            print(g.nombre, "-", g.edad, "-", g.nombre_duenio)
# a) Crear centros
cv1 = CentroVeterinario("Veterinaria Norte")
cv2 = CentroVeterinario("Veterinaria Sur")

# Crear perros
p1 = Perro("Firulais", 5, "Juan", True, True)
p2 = Perro("Max", 3, "Ana", False, True)
p3 = Perro("Rocky", 5, "Carlos", True, False)
p4 = Perro("Toby", 2, "Luis", False, True)

# Crear gatos
g1 = Gato("Michi", 2, "Juan", True, True)
g2 = Gato("Luna", 4, "Ana", False, False)
g3 = Gato("Simba", 1, "Carlos", True, True)
g4 = Gato("Nala", 3, "Luis", False, False)

# Agregar animales a centros
cv1.agregar_perro(p1)
cv1.agregar_perro(p2)
cv1.agregar_gato(g1)
cv1.agregar_gato(g2)

cv2.agregar_perro(p3)
cv2.agregar_perro(p4)
cv2.agregar_gato(g3)
cv2.agregar_gato(g4)

# b) Ordenar perros
cv1.ordenar_perros()
cv2.ordenar_perros()

# c) Ordenar gatos
cv1.ordenar_gatos()
cv2.ordenar_gatos()

# Mostrar datos
cv1.mostrar_animales()
cv2.mostrar_animales()

# d) Verificar animales por dueño
def contar_animales_por_duenio(centros):
    conteo = {}

    for centro in centros:
        for p in centro.perros:
            conteo[p.nombre_duenio] = conteo.get(p.nombre_duenio, 0) + 1
        for g in centro.gatos:
            conteo[g.nombre_duenio] = conteo.get(g.nombre_duenio, 0) + 1

    print("\nCantidad de animales por dueño:")
    for duenio, cantidad in conteo.items():
        print(duenio, "tiene", cantidad, "animal(es)")
contar_animales_por_duenio([cv1, cv2])