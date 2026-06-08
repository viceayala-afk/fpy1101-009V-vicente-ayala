# Sistema de Gestión de Préstamos de Biblioteca

stock_libros = 120
capacidad_maxima = 120

prestamos_activos = 0
total_prestamos_sesion = 0

print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")

while True:
    print("\n===MENÚ PRINCIPAL===")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    # Opción 1
    if opcion == "1":
        print(f"\nLibros disponibles: {stock_libros}")

    # Opción 2
    elif opcion == "2":
        try:
            cantidad = int(input("Ingrese la cantidad de libros a prestar: "))

            if cantidad <= 0:
                print("La cantidad debe ser mayor que 0.")
            elif cantidad > stock_libros:
                print("No hay suficientes libros disponibles para realizar el préstamo.")
            else:
                stock_libros -= cantidad
                prestamos_activos += cantidad
                total_prestamos_sesion += cantidad

                print(f"Préstamo realizado con éxito.")
                print(f"Libros disponibles: {stock_libros}")

        except ValueError:
            print("Debe ingresar un número entero válido.")

    # Opción 3
    elif opcion == "3":
        try:
            cantidad = int(input("Ingrese la cantidad de libros a devolver: "))

            if cantidad <= 0:
                print("La cantidad debe ser mayor que 0.")
            elif cantidad > prestamos_activos:
                print("No puede devolver más libros de los que están prestados.")
            elif stock_libros + cantidad > capacidad_maxima:
                print("La devolución supera la capacidad máxima de la biblioteca.")
            else:
                stock_libros += cantidad
                prestamos_activos -= cantidad

                print("Devolución realizada con éxito.")
                print(f"Libros disponibles: {stock_libros}")

        except ValueError:
            print("Debe ingresar un número entero válido.")

    # Opción 4
    elif opcion == "4":
        print("\n=== HISTORIAL DE PRÉSTAMOS ===")
        print(f"Préstamos activos: {prestamos_activos}")
        print(f"Total de préstamos realizados durante la sesión: {total_prestamos_sesion}")

    # Opción 5
    elif opcion == "5":
        print("\nGracias por utilizar nuestro software, hasta la próxima.")
        break

    # Opción inválida
    else:
        print("Opción no válida. Intente nuevamente.")