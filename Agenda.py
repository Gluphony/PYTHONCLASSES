contactos = []

# Ciclo while para el menú
while True:
    print("\n========================")
    print("    AGENDA PERSONAL     ")
    print("========================")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")
    
    opcion = input("Elige una opcion: ")
    
    if opcion == "1":
        nombre = input("Ingresa el nombre: ").strip()
        contactos.append(nombre)
        print("Contacto agregado.")
        
    elif opcion == "2":
        print("Lista de contactos:")
        # Ciclo for para mostrar contactos
        for nombre in contactos:
            print(nombre)
            
    elif opcion == "3":
        nombre = input("Ingresa el nombre a buscar: ")
        if nombre in contactos:
            print("El contacto si existe.")
        else:
            print("El contacto no existe.")
            
    elif opcion == "4":
        nombre = input("Ingresa el nombre a eliminar: ")
        if nombre in contactos:
            contactos.remove(nombre)
            print("Contacto eliminado.")
        else:
            print("El contacto no existe.")
            
    elif opcion == "5":
        print("Saliendo...Chao")
        break  # Termina el ciclo while