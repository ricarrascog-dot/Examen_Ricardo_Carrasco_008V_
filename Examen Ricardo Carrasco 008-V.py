def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def cupos_tipo(tipo, planes, inscripciones): 
    total = 0

    for codigo in planes:
        if planes[codigo][1].lower() == tipo.lower():
            total += inscripciones[codigo][1]

    print(f"El total de cupos disponibles es: {total}")


def busqueda_precio(p_min, p_max, planes, inscripciones):
    lista = []

    for codigo in inscripciones:
        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]

        if p_min <= precio <= p_max and cupos != 0:
            nombre = planes[codigo][0]
            lista.append(f"{nombre}--{codigo}")

    lista.sort()

    if len(lista) == 0:
        print("No hay planes en ese rango de precios")
    else:
        print("Los planes encontrados son:", lista)


def buscar_codigo(codigo, planes):
    codigo = codigo.upper()

    for cod in planes:
        if cod.upper() == codigo:
            return True

    return False


def actualizar_precio(codigo, nuevo_precio, planes, inscripciones):
    codigo = codigo.upper()

    if buscar_codigo(codigo, planes):

        for cod in inscripciones:
            if cod.upper() == codigo:
                inscripciones[cod][0] = nuevo_precio
                return True

    return False


# VALIDACIONES

def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    return tipo.lower() in ["mensual", "trimestral", "anual"]


def validar_duracion(duracion):
    return duracion > 0


def validar_acceso_piscina(valor):
    return valor.lower() in ["s", "n"]


def validar_incluye_clases(valor):
    return valor.lower() in ["s", "n"]


def validar_horario(horario):
    return horario.strip() != ""


def validar_precio(precio):
    return precio > 0


def validar_cupos(cupos):
    return cupos >= 0


def agregar_plan(codigo, nombre, tipo, duracion,
                 acceso_piscina, incluye_clases,
                 horario, precio, cupos,
                 planes, inscripciones):

    if buscar_codigo(codigo, planes):
        return False

    planes[codigo] = [
        nombre,
        tipo,
        duracion,
        acceso_piscina,
        incluye_clases,
        horario
    ]

    inscripciones[codigo] = [precio, cupos]

    return True


def eliminar_plan(codigo, planes, inscripciones):
    codigo = codigo.upper()

    if buscar_codigo(codigo, planes):

        codigo_real = ""

        for cod in planes:
            if cod.upper() == codigo:
                codigo_real = cod
                break

        del planes[codigo_real]
        del inscripciones[codigo_real]

        return True

    return False


# ==========================
# PROGRAMA PRINCIPAL
# ==========================

planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}

while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    # OPCION 1
    if opcion == 1:
        tipo = input("Ingrese tipo de plan a consultar: ")
        cupos_tipo(tipo, planes, inscripciones)

    # OPCION 2
    elif opcion == 2:

        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("Debe ingresar valores válidos")

            except ValueError:
                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max, planes, inscripciones)

    # OPCION 3
    elif opcion == 3:

        seguir = "s"

        while seguir.lower() == "s":

            codigo = input("Ingrese código del plan: ")

            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        break
                    else:
                        print("El precio debe ser positivo")
                except ValueError:
                    print("Debe ingresar un valor entero")

            if actualizar_precio(
                    codigo,
                    nuevo_precio,
                    planes,
                    inscripciones):
                print("Precio actualizado")
            else:
                print("El código no existe")

            seguir = input("¿Desea actualizar otro precio (s/n)?: ")

    # OPCION 4
    elif opcion == 4:

        codigo = input("Ingrese código del plan: ")
        nombre = input("Ingrese nombre del plan: ")
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ")

        try:
            duracion = int(input("Ingrese duración (meses): "))
            acceso = input("¿Incluye acceso a piscina? (s/n): ")
            clases = input("¿Incluye clases grupales? (s/n): ")
            horario = input("Ingrese horario: ")
            precio = int(input("Ingrese precio: "))
            cupos = int(input("Ingrese cupos: "))
        except ValueError:
            print("Error: duración, precio y cupos deben ser enteros")
            continue

        if not validar_codigo(codigo):
            print("Código inválido")

        elif buscar_codigo(codigo, planes):
            print("El código ya existe")

        elif not validar_nombre(nombre):
            print("Nombre inválido")

        elif not validar_tipo(tipo):
            print("Tipo inválido")

        elif not validar_duracion(duracion):
            print("Duración inválida")

        elif not validar_acceso_piscina(acceso):
            print("Valor de acceso a piscina inválido")

        elif not validar_incluye_clases(clases):
            print("Valor de clases grupales inválido")

        elif not validar_horario(horario):
            print("Horario inválido")

        elif not validar_precio(precio):
            print("Precio inválido")

        elif not validar_cupos(cupos):
            print("Cupos inválidos")

        else:

            acceso_bool = acceso.lower() == "s"
            clases_bool = clases.lower() == "s"

            if agregar_plan(
                codigo.upper(),
                nombre,
                tipo.lower(),
                duracion,
                acceso_bool,
                clases_bool,
                horario,
                precio,
                cupos,
                planes,
                inscripciones
            ):
                print("Plan agregado")
            else:
                print("El código ya existe")

    # OPCION 5
    elif opcion == 5:

        codigo = input("Ingrese código del plan: ")

        if eliminar_plan(codigo, planes, inscripciones):
            print("Plan eliminado")
        else:
            print("El código no existe")

    # OPCION 6
    elif opcion == 6:
        print("Programa finalizado.")
        break