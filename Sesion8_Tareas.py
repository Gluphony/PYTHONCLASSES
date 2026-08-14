import os

ARCHIVO = "contactos.txt"

def mostrar_menu():
    print("\n========= AGENDA =========")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")

def agregar_contacto():
    print("\n--- Agregar Contacto ---")
    
    # Validación c) Nombre no vacío
    while True:
        nombre = input("Ingresa el nombre: ").strip()
        if not nombre:
            print("Error: El nombre no puede estar vacío.")
            continue
        break
        
    # Validación d) Teléfono no vacío y e) Teléfono solo números
    while True:
        telefono = input("Ingresa el teléfono: ").strip()
        if not telefono:
            print("Error: El teléfono no puede estar vacío.")
            continue
        if not telefono.isdigit():
            print("Error: El teléfono debe contener únicamente números.")
            continue
        break
        
    # Guardar en archivo
    with open(ARCHIVO, "a", encoding="utf-8") as file:
        file.write(f"{nombre},{telefono}\n")
    print("¡Contacto agregado con éxito!")

def mostrar_contactos():
    print("\n--- Lista de Contactos ---")
    try:
        # Validación b) FileNotFoundError manejado aquí
        with open(ARCHIVO, "r", encoding="utf-8") as file:
            contactos = file.readlines()
            if not contactos:
                print("La agenda está vacía.")
            else:
                for contacto in contactos:
                    nombre, telefono = contacto.strip().split(",")
                    print(f"Nombre: {nombre} | Teléfono: {telefono}")
    except FileNotFoundError:
        print("Error: El archivo de contactos aún no existe. ¡Agrega uno primero!")

def buscar_contacto():
    print("\n--- Buscar Contacto ---")
    try:
        nombre_buscar = input("Ingresa el nombre a buscar: ").strip().lower()
        if not nombre_buscar:
            print("Error: El nombre no puede estar vacío.")
            return

        encontrado = False
        with open(ARCHIVO, "r", encoding="utf-8") as file:
            for linea in file:
                nombre, telefono = linea.strip().split(",")
                if nombre.lower() == nombre_buscar:
                    print(f"\n¡Encontrado! -> Nombre: {nombre} | Teléfono: {telefono}")
                    encontrado = True
                    break
        
        if not encontrado:
            print("No se encontró ningún contacto con ese nombre.")

    except FileNotFoundError:
        print("Error: El archivo de contactos aún no existe.")

def eliminar_contacto():
    print("\n--- Eliminar Contacto ---")
    try:
        nombre_eliminar = input("Ingresa el nombre del contacto a eliminar: ").strip().lower()
        if not nombre_eliminar:
            print("Error: El nombre no puede estar vacío.")
            return

        archivo_temporal = "temp.txt"
        eliminado = False

        # Leer el original y escribir en el temporal excluyendo el contacto a eliminar
        with open(ARCHIVO, "r", encoding="utf-8") as file, open(archivo_temporal, "w", encoding="utf-8") as temp:
            for linea in file:
                nombre = linea.strip().split(",")[0]
                if nombre.lower() != nombre_eliminar:
                    temp.write(linea)
                else:
                    eliminado = True
        
        # Reemplazar el archivo original con el temporal
        os.replace(archivo_temporal, ARCHIVO)

        if eliminado:
            print("El contacto ha sido eliminado exitosamente.")
        else:
            print("No se encontró ningún contacto con ese nombre para eliminar.")

    except FileNotFoundError:
        print("Error: El archivo de contactos aún no existe.")
        if os.path.exists("temp.txt"):
            os.remove("temp.txt")

def main():
    while True:
        mostrar_menu()
        try:
            # Validación a) ValueError si ingresan texto en lugar de número
            opcion = int(input("\nSelecciona una opción (1-5): "))
            
            if opcion == 1:
                agregar_contacto()
            elif opcion == 2:
                mostrar_contactos()
            elif opcion == 3:
                buscar_contacto()
            elif opcion == 4:
                eliminar_contacto()
            elif opcion == 5:
                print("\nGuardando datos... Saliendo del programa. ¡Hasta luego!")
                break
            else:
                # Validación f) Validar que la opción del menú exista
                print("Error: Opción inválida. Por favor, elige un número del 1 al 5.")
                
        except ValueError:
            print("Error: Ingresaste texto o caracteres inválidos. Debes ingresar un número.")

if __name__ == "__main__":
    main()