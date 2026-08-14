class Persona:
    def __init__(self,nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def saludar(self):
        print("Hola, Soy", self.nombre)
    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)

 

class Estudiante:

    def __init__(self, nombre, carrera, promedio):

        self.nombre = nombre

        self.carrera = carrera

        self.promedio = promedio

    def estudiar(self):

        print(self.nombre, "está estudiando")

    def mostrar_datos(self):

        print("Nombre:", self.nombre)

        print("Carrera:", self.carrera)

        print("Promedio:", self.promedio)

class Docente:

    def __init__(self, nombre, especialidad, experiencia):

        self.nombre = nombre

        self.especialidad = especialidad

        self.experiencia = experiencia

    def enseñar(self):

        print(self.nombre, "está enseñando")

    def mostrar_datos(self):

        print("Nombre:", self.nombre)

        print("Especialidad:", self.especialidad)

        print("Experiencia:", self.experiencia) 

persona1 = Persona("Juan", 25)

estudiante1 = Estudiante("María", "Ingeniería", 9.5)

docente1 = Docente("Carlos", "Matemáticas", 10)

 

print ("\n=============================")

print("           PERSONA    ")

print("=================================")

persona1.mostrar_datos()

persona1.saludar()

print ("\n=============================")

print("           ESTUDIANTE    ")

print("=================================")

estudiante1.mostrar_datos()

estudiante1.estudiar()

print ("\n=============================")

print("           DOCENTE    ")

print("=================================")

docente1.mostrar_datos()

docente1.enseñar()