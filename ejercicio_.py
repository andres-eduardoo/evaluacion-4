

def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad):
    return edad.isdigit() and int(edad) > 0


def validar_nota(nota):
    try:
        nota = float(nota)
        return 1.0 <= nota <= 7.0
    except ValueError:
        return False


# ---------- FUNCIONES DEL MENÚ ----------

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")


# ---------- FUNCIONES PRINCIPALES ----------

def agregar_estudiante(lista_estudiantes):
    nombre = input("Ingrese nombre del estudiante: ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío.")
        return

    edad = input("Ingrese edad: ")

    if not validar_edad(edad):
        print("Error: La edad debe ser un número entero mayor que cero.")
        return

    nota = input("Ingrese nota (1.0 - 7.0): ")

    if not validar_nota(nota):
        print("Error: La nota debe estar entre 1.0 y 7.0.")
        return

    estudiante = {
        "nombre": nombre.strip(),
        "edad": int(edad),
        "nota": float(nota),
        "aprobado": False
    }

    lista_estudiantes.append(estudiante)
    print("Estudiante registrado correctamente.")


def buscar_estudiante(lista_estudiantes, nombre):
    for posicion in range(len(lista_estudiantes)):
        if lista_estudiantes[posicion]["nombre"] == nombre:
            return posicion
    return -1


def actualizar_estados(lista_estudiantes):
    for estudiante in lista_estudiantes:
        estudiante["aprobado"] = estudiante["nota"] >= 4.0


def mostrar_estudiantes(lista_estudiantes):
    actualizar_estados(lista_estudiantes)

    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return

    print("\n=== LISTA DE ESTUDIANTES ===\n")

    for estudiante in lista_estudiantes:
        estado = "APROBADO" if estudiante["aprobado"] else "REPROBADO"

        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado}")
        print("*" * 45)


def main():
    estudiantes = []

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_estudiante(estudiantes)

        elif opcion == 2:
            nombre = input("Ingrese el nombre a buscar: ")

            posicion = buscar_estudiante(estudiantes, nombre)

            if posicion != -1:
                estudiante = estudiantes[posicion]

                print("\nEstudiante encontrado")
                print(f"Posición: {posicion}")
                print(f"Nombre: {estudiante['nombre']}")
                print(f"Edad: {estudiante['edad']}")
                print(f"Nota: {estudiante['nota']}")
                print(f"Aprobado: {estudiante['aprobado']}")
            else:
                print("Estudiante no encontrado.")

        elif opcion == 3:
            nombre = input("Ingrese el nombre del estudiante a eliminar: ")

            posicion = buscar_estudiante(estudiantes, nombre)

            if posicion != -1:
                estudiantes.pop(posicion)
                print("Estudiante eliminado correctamente.")
            else:
                print(f"El estudiante '{nombre}' no se encuentra registrado.")

        elif opcion == 4:
            actualizar_estados(estudiantes)
            print("Estados actualizados correctamente.")

        elif opcion == 5:
            mostrar_estudiantes(estudiantes)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break
