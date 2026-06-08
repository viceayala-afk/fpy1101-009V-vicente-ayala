# Contadores
especialistas = 0
residentes = 0

# Validar cantidad de médicos a registrar
while True:
    try:
        cantidad = int(input("¿Cuántos médicos desea registrar?: "))
        if cantidad > 0:
            break
        else:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
    except ValueError:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")

# Registro de médicos
for i in range(1, cantidad + 1):
    print(f"\n--- Registro del médico {i} ---")

    # Validar nombre profesional
    while True:
        nombre = input("Ingrese el nombre profesional: ")

        if len(nombre) >= 6 and " " not in nombre:
            break
        else:
            print("Nombre profesional inválido. Debe tener al menos 6 caracteres y no contener espacios.")

    # Validar experiencia clínica
    while True:
        try:
            experiencia = int(input("Ingrese los años de experiencia clínica: "))
            if experiencia > 0:
                break
            else:
                print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")
        except ValueError:
            print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")

    # Clasificación
    if experiencia > 5:
        categoria = "Especialista Senior"
        especialistas += 1
    else:
        categoria = "Residente Junior"
        residentes += 1

    print(f"Clasificación: {categoria}")

# Resumen final
print("\n===== RESUMEN FINAL =====")
print(f"¡El hospital cuenta con {especialistas} Especialistas Senior y {residentes} Residentes Junior! ¡Sistema listo para operar!")