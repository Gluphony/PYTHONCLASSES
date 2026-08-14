import os

ARCHIVO_CONTACTOS = "contactos.txt"


def crear_archivo_si_no_existe():
    """Crea el archivo de contactos si no existe."""
    try:
        if not os.path.exists(ARCHIVO_CONTACTOS):
            with open(ARCHIVO_CONTACTOS, 'w', encoding='utf-8') as archivo:
                pass
    except Exception as e:
        print(f"Error al crear el archivo: {e}")


def agregar_contacto():
    """Agrega un nuevo contacto al archivo."""
    try:
        nombre = input("Ingrese el nombre del contacto: ").strip()
        
        if not nombre:
            print("Error: El nombre no puede estar vacío.")
            return
        
        telefono = input("Ingrese el teléfono del contacto: ").strip()
        
        if not telefono:
            print("Error: El teléfono no puede estar vacío.")
            return
        
        if not telefono.isdigit():
            print("Error: El teléfono debe contener únicamente números.")
            return
        
        with open(ARCHIVO_CONTACTOS, 'a', encoding='utf-8') as archivo:
            archivo.write(f"{nombre},{telefono}\n")
        
        print(f"Contacto '{nombre}' agregado exitosamente.")
    
    except ValueError as e:
        print(f"Error de entrada: {e}")
    except Exception as e:
        print(f"Error al agregar contacto: {e}")


def mostrar_contactos():
    """Lee y muestra todos los contactos del archivo."""
    try:
        with open(ARCHIVO_CONTACTOS, 'r', encoding='utf-8') as archivo:
            contactos = archivo.readlines()
        
        if not contactos:
            print("No hay contactos registrados.")
            return
        
        print("\n" + "="*40)
        print("          LISTA DE CONTACTOS")
        print("="*40)
        
        for i, contacto in enumerate(contactos, 1):
            nombre, telefono = contacto.strip().split(',')
            print(f"{i}. Nombre: {nombre} | Teléfono: {telefono}")
        
        print("="*40 + "\n")
    
    except FileNotFoundError:
        print("Error: El archivo de contactos no existe.")
    except ValueError:
        print("Error: El archivo contiene datos con formato incorrecto.")
    except Exception as e:
        print(f"Error al mostrar contactos: {e}")


def buscar_contacto():
    """Busca un contacto por nombre en el archivo."""
    try:
        nombre_buscar = input("Ingrese el nombre a buscar: ").strip()
        
        if not nombre_buscar:
            print("Error: El nombre no puede estar vacío.")
            return
        
        with open(ARCHIVO_CONTACTOS, 'r', encoding='utf-8') as archivo:
            contactos = archivo.readlines()
        
        encontrado = False
        print("\n" + "="*40)
        print("       RESULTADO DE LA BÚSQUEDA")
        print("="*40)
        
        for contacto in contactos:
            nombre, telefono = contacto.strip().split(',')
            if nombre.lower() == nombre_buscar.lower():
                print(f"Contacto encontrado:")
                print(f"   Nombre: {nombre}")
                print(f"   Teléfono: {telefono}")
                encontrado = True
                break
        
        if not encontrado:
            print(f"El contacto '{nombre_buscar}' no existe en la agenda.")
        
        print("="*40 + "\n")
    
    except FileNotFoundError:
        print("Error: El archivo de contactos no existe.")
    except ValueError:
        print("Error: El archivo contiene datos con formato incorrecto.")
    except Exception as e:
        print(f"Error al buscar contacto: {e}")


def eliminar_contacto():
    """Elimina un contacto del archivo usando un archivo temporal."""
    try:
        nombre_eliminar = input("Ingrese el nombre del contacto a eliminar: ").strip()
        
        if not nombre_eliminar:
            print("Error: El nombre no puede estar vacío.")
            return
        
        with open(ARCHIVO_CONTACTOS, 'r', encoding='utf-8') as archivo:
            contactos = archivo.readlines()
        
        encontrado = False
        archivo_temp = "contactos_temp.txt"
        
        with open(archivo_temp, 'w', encoding='utf-8') as temp:
            for contacto in contactos:
                nombre, telefono = contacto.strip().split(',')
                if nombre.lower() != nombre_eliminar.lower():
                    temp.write(f"{nombre},{telefono}\n")
                else:
                    encontrado = True
        
        if encontrado:
            os.remove(ARCHIVO_CONTACTOS)
            os.rename(archivo_temp, ARCHIVO_CONTACTOS)
            print(f"Contacto '{nombre_eliminar}' eliminado exitosamente.")
        else:
            os.remove(archivo_temp)
            print(f"El contacto '{nombre_eliminar}' no existe en la agenda.")
    
    except FileNotFoundError:
        print("Error: El archivo de contactos no existe.")
    except ValueError:
        print("Error: El archivo contiene datos con formato incorrecto.")
    except Exception as e:
        print(f"Error al eliminar contacto: {e}")


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "="*40)
    print("         AGENDA DE CONTACTOS")
    print("="*40)
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")
    print("="*40)


def main():
    """Función principal del programa."""
    crear_archivo_si_no_existe()
    
    while True:
        try:
            mostrar_menu()
            opcion = input("Seleccione una opción (1-5): ").strip()
            
            if opcion == '1':
                agregar_contacto()
            
            elif opcion == '2':
                mostrar_contactos()
            
            elif opcion == '3':
                buscar_contacto()
            
            elif opcion == '4':
                eliminar_contacto()
            
            elif opcion == '5':
                print("\nGracias por usar la Agenda de Contactos. Hasta pronto.")
                break
            
            else:
                print("Error: Opción no válida. Por favor, seleccione un número del 1 al 5.")
        
        except KeyboardInterrupt:
            print("\nPrograma interrumpido por el usuario.")
            break
        except Exception as e:
            print(f"Error inesperado: {e}")


if __name__ == "__main__":
    main()
