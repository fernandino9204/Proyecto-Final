def solicitar_dato_numerico(mensaje, nombre_dato):
    """Solicita un dato numérico y evita entradas vacías o inválidas."""
    while True:
        dato = input(mensaje).strip()

        if not dato:
            print(f"Error: el campo {nombre_dato} no puede estar vacío.")
            continue

        try:
            valor = float(dato)
        except ValueError:
            print(f"Error: {nombre_dato} debe ser un valor numérico.")
            continue

        if valor <= 0:
            print(f"Error: {nombre_dato} debe ser mayor que cero.")
            continue

        return valor


def solicitar_nombre(mensaje, nombre_dato):
    """Solicita un nombre o apellido con mayúscula inicial y minúsculas."""
    while True:
        dato = input(mensaje).strip()

        if not dato:
            print(f"Error: el campo {nombre_dato} no puede estar vacío.")
            continue

        palabras = dato.split()

        # Verifica que cada palabra tenga el formato correcto
        formato_correcto = True

        for palabra in palabras:
            if not palabra.isalpha():
                formato_correcto = False
                break

            if not palabra[0].isupper() or not palabra[1:].islower():
                formato_correcto = False
                break

        if not formato_correcto:
            print(
                f"Error: {nombre_dato} debe comenzar con mayúscula "
                "y continuar con minúsculas."
            )
            print("Ejemplo válido: Juan, María, Juan Carlos.")
            continue

        return dato


def calcular_imc(peso, estatura):
    """Calcula el IMC utilizando peso en kilogramos y estatura en metros."""
    return peso / (estatura ** 2)


def clasificar_imc(imc):
    """Devuelve la clasificación correspondiente al valor del IMC."""
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"


def main():
    """Ejecuta el programa principal."""
    print("=" * 45)
    print("       CALCULADORA DE ÍNDICE DE MASA CORPORAL")
    print("=" * 45)

    nombre = solicitar_nombre(
        "Ingresa tu nombre: ",
        "el nombre"
    )

    apellido = solicitar_nombre(
        "Ingresa tu apellido: ",
        "el apellido"
    )

    edad = solicitar_dato_numerico(
        "Ingresa tu edad: ",
        "la edad"
    )

    peso = solicitar_dato_numerico(
        "Ingresa tu peso en kilogramos: ",
        "el peso"
    )

    estatura = solicitar_dato_numerico(
        "Ingresa tu estatura en metros: ",
        "la estatura"
    )

    imc = calcular_imc(peso, estatura)
    clasificacion = clasificar_imc(imc)

    print("\n" + "=" * 45)
    print("RESULTADOS")
    print("=" * 45)
    print(f"Nombre: {nombre} {apellido}")
    print(f"Edad: {edad:.0f} años")
    print(f"Peso: {peso:.2f} kg")
    print(f"Estatura: {estatura:.2f} m")
    print(f"IMC: {imc:.2f}")
    print(f"Clasificación: {clasificacion}")
    print("=" * 45)


if __name__ == "__main__":
    main()
input()