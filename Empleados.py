# ================================================
# SISTEMA DE EMPLEADOS - PROGRAMACIÓN ORIENTADA A OBJETOS
# ================================================

# ================================================
# CLASE PERSONA (Clase base)
# ================================================
class Persona:
    """Clase base que define los atributos y métodos comunes de una persona."""
    
    def __init__(self, nombre, edad):
        """Constructor de la clase Persona."""
        self.nombre = nombre
        self.edad = edad
    
    def mostrar_datos(self):
        """Muestra los datos básicos de la persona."""
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")


# ================================================
# CLASE EMPLEADO (Hereda de Persona)
# ================================================
class Empleado(Persona):
    """Clase que representa un empleado. Hereda de Persona."""
    
    def __init__(self, nombre, edad, salario):
        """Constructor de la clase Empleado."""
        super().__init__(nombre, edad)
        self.salario = salario
    
    def mostrar_datos(self):
        """Muestra los datos del empleado incluyendo salario."""
        super().mostrar_datos()
        print(f"Salario: C$ {self.salario:,.2f}")
    
    def trabajar(self):
        """Método que simula que el empleado está trabajando."""
        print(f"{self.nombre} está trabajando.")


# ================================================
# CLASE DOCENTE (Hereda de Empleado)
# ================================================
class Docente(Empleado):
    """Clase que representa un docente. Hereda de Empleado."""
    
    def __init__(self, nombre, edad, salario, especialidad):
        """Constructor de la clase Docente."""
        super().__init__(nombre, edad, salario)
        self.especialidad = especialidad
    
    def mostrar_datos(self):
        """Muestra los datos del docente incluyendo especialidad."""
        super().mostrar_datos()
        print(f"Especialidad: {self.especialidad}")
    
    def impartir_capacitacion(self):
        """Método que simula que el docente está impartiendo capacitación."""
        print(f"{self.nombre} está impartiendo capacitación en {self.especialidad}.")


# ================================================
# CLASE ADMINISTRATIVO (Hereda de Empleado)
# ================================================
class Administrativo(Empleado):
    """Clase que representa un administrativo. Hereda de Empleado."""
    
    def __init__(self, nombre, edad, salario, departamento):
        """Constructor de la clase Administrativo."""
        super().__init__(nombre, edad, salario)
        self.departamento = departamento
    
    def mostrar_datos(self):
        """Muestra los datos del administrativo incluyendo departamento."""
        super().mostrar_datos()
        print(f"Departamento: {self.departamento}")
    
    def administrar(self):
        """Método que simula tareas administrativas."""
        print(f"{self.nombre} está realizando tareas administrativas en {self.departamento}.")


# ================================================
# CLASE SUPERVISOR (No hereda de ninguna clase)
# ================================================
class Supervisor:
    """Clase que proporciona funcionalidades de supervisor."""
    
    def supervisar(self):
        """Método que simula la supervisión de un proyecto."""
        print(f"Supervisando proyecto...")


# ================================================
# CLASE COORDINADOR (Herencia Múltiple)
# Hereda de Docente y Supervisor
# ================================================
class Coordinador(Docente, Supervisor):
    """Clase que representa un coordinador.
    Hereda de Docente y Supervisor (herencia múltiple).
    Combina las funcionalidades de docente y supervisor."""
    
    def __init__(self, nombre, edad, salario, especialidad):
        """Constructor de la clase Coordinador."""
        Docente.__init__(self, nombre, edad, salario, especialidad)
    
    def coordinar(self):
        """Método que simula que el coordinador está coordinando actividades."""
        print(f"{self.nombre} está coordinando actividades de capacitación y supervisión.")


# ================================================
# PROGRAMA PRINCIPAL - DEMOSTRACIÓN
# ================================================

def main():
    print("="*60)
    print("    SISTEMA DE EMPLEADOS - DEMOSTRACIÓN OOP")
    print("="*60)
    
    # Crear objeto de la clase Persona
    print("\n--- OBJETO: Persona ---")
    persona = Persona("Juan García", 45)
    persona.mostrar_datos()
    
    # Crear objeto de la clase Empleado
    print("\n--- OBJETO: Empleado ---")
    empleado = Empleado("María López", 35, 2500)
    empleado.mostrar_datos()
    empleado.trabajar()
    
    # Crear objeto de la clase Docente
    print("\n--- OBJETO: Docente ---")
    docente = Docente("Carlos Ruiz", 40, 3000, "Python")
    docente.mostrar_datos()
    docente.trabajar()  # Método heredado de Empleado
    docente.impartir_capacitacion()
    
    # Crear objeto de la clase Administrativo
    print("\n--- OBJETO: Administrativo ---")
    administrativo = Administrativo("Ana González", 38, 2200, "Recursos Humanos")
    administrativo.mostrar_datos()
    administrativo.trabajar()  # Método heredado de Empleado
    administrativo.administrar()
    
    # Crear objeto de la clase Coordinador (Herencia Múltiple)
    print("\n--- OBJETO: Coordinador (Herencia Múltiple) ---")
    coordinador = Coordinador("Roberto Martínez", 50, 4000, "Gestión de Proyectos")
    coordinador.mostrar_datos()  # Método heredado de Persona/Empleado/Docente
    coordinador.trabajar()  # Método heredado de Empleado
    coordinador.impartir_capacitacion()  # Método heredado de Docente
    coordinador.supervisar()  # Método heredado de Supervisor
    coordinador.coordinar()  # Método propio de Coordinador
    
    # Resumen conceptual
    print("\n" + "="*60)
    print("    RESUMEN CONCEPTUAL - RELACIÓN ENTRE CONCEPTOS OOP")
    print("="*60)
    print("""
ENCAPSULACIÓN:
    ¿Para qué sirve? → Proteger la información de un objeto.
    Ejemplo práctico → Ocultar el salario de un empleado mediante un
                       atributo privado (__salario).

HERENCIA:
    ¿Para qué sirve? → Reutilizar atributos y métodos de una clase existente.
    Ejemplo práctico → Empleado hereda de Persona.
                    → Docente y Administrativo heredan de Empleado.
                    → Ambas heredan nombre, edad y salario sin duplicar código.

HERENCIA MÚLTIPLE:
    ¿Para qué sirve? → Combinar características de dos o más clases.
    Ejemplo práctico → Coordinador hereda de Docente y Supervisor.
                    → Puede enseñar, supervisar y coordinar sin duplicar código.
    """)
    print("="*60)


# Ejecutar el programa
if __name__ == "__main__":
    main()
