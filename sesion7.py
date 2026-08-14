class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_datos(self):
        print("Hola, mi nombre es", self.nombre, "y tengo", self.edad, "años")


class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera


est1 = Estudiante("Juan", 20, "Ingeniería")
est1.mostrar_datos()

print(est1.nombre)    # Juan
print(est1.edad)      # 20
print(est1.carrera)   # Ingeniería