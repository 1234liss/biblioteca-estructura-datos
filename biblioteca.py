libros = {}
codigos = set()

def registrar_libro():
    codigo = input("Ingrese código del libro: ")

    if codigo in codigos:
        print("El libro ya está registrado.")
        return

    titulo = input("Ingrese título del libro: ")
    autor = input("Ingrese autor del libro: ")

    libros[codigo] = {
        "titulo": titulo,
        "autor": autor
    }

    codigos.add(codigo)

    print("Libro registrado correctamente.")


def mostrar_libros():
    if not libros:
        print("No hay libros registrados.")
        return

    for codigo, datos in libros.items():
        print("\nCódigo:", codigo)
        print("Título:", datos["titulo"])
        print("Autor:", datos["autor"])


def buscar_libro():
    codigo = input("Ingrese el código del libro: ")

    if codigo in libros:
        print("Título:", libros[codigo]["titulo"])
        print("Autor:", libros[codigo]["autor"])
    else:
        print("Libro no encontrado.")


while True:

    print("\n--- Sistema Biblioteca ---")
    print("1. Registrar libro")
    print("2. Mostrar libros")
    print("3. Buscar libro")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_libro()

    elif opcion == "2":
        mostrar_libros()

    elif opcion == "3":
        buscar_libro()

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida.")