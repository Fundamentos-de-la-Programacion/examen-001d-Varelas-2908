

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


def stock_plataforma(plataforma, juegos, inventario):
    total = 0
    for codigo in juegos:
        if juegos[codigo][1].lower() == plataforma.lower():
            total += inventario[codigo][1]
    print(f"El total de stock disponibles es: {total}")


def busqueda_precio(p_min, p_max, juegos, inventario):
    lista = []

    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]

        if p_min <= precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            lista.append(f"{titulo}--{codigo}")

    lista.sort()

    if len(lista) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        print("Los juegos encontrados son:", lista)


def buscar_codigo(codigo, inventario):
    codigo = codigo.upper()

    for cod in inventario:
        if cod.upper() == codigo:
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, inventario):
    codigo = codigo.upper()

    if buscar_codigo(codigo, inventario):
        for cod in inventario:
            if cod.upper() == codigo:
                inventario[cod][0] = nuevo_precio
                return True
    return False


def agregar_juego(codigo, titulo, plataforma, genero,
                  clasificacion, multiplayer,
                  editor, precio, stock,
                  juegos, inventario):

    if buscar_codigo(codigo, inventario):
        return False

    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasificacion,
        multiplayer,
        editor
    ]

    inventario[codigo] = [precio, stock]

    return True


def eliminar_juego(codigo, juegos, inventario):
    codigo = codigo.upper()

    if buscar_codigo(codigo, inventario):
        for cod in list(inventario.keys()):
            if cod.upper() == codigo:
                del inventario[cod]
                del juegos[cod]
                return True
    return False




def validar_codigo(codigo, inventario):
    if codigo.strip() == "":
        return False
    if buscar_codigo(codigo, inventario):
        return False
    return True


def validar_titulo(titulo):
    return titulo.strip() != ""


def validar_plataforma(plataforma):
    return plataforma.strip() != ""


def validar_genero(genero):
    return genero.strip() != ""


def validar_clasificacion(clasificacion):
    return clasificacion in ("E", "T", "M")


def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ("s", "n")


def validar_editor(editor):
    return editor.strip() != ""


def validar_precio(precio):
    return precio > 0


def validar_stock(stock):
    return stock >= 0




juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}

opcion = 0

while opcion != 6:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    
    if opcion == 1:
        plataforma = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plataforma, juegos, inventario)

    
    elif opcion == 2:

        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
            except ValueError:
                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max, juegos, inventario)

    
    elif opcion == 3:

        continuar = "s"

        while continuar.lower() == "s":

            codigo = input("Ingrese código del juego: ")

            while True:
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        break
                except ValueError:
                    print("Debe ingresar un número entero.")

            if actualizar_precio(codigo, nuevo_precio, inventario):
                print("Precio actualizado")
            else:
                print("El código no existe")

            continuar = input("¿Desea actualizar otro precio (s/n)?: ")

    
    elif opcion == 4:

        codigo = input("Ingrese código del juego: ")
        titulo = input("Ingrese título: ")
        plataforma = input("Ingrese plataforma: ")
        genero = input("Ingrese género: ")
        clasificacion = input("Ingrese clasificación: ").upper()
        multiplayer = input("¿Es multiplayer? (s/n): ").lower()
        editor = input("Ingrese editor: ")

        try:
            precio = int(input("Ingrese precio: "))
            stock = int(input("Ingrese stock: "))
        except ValueError:
            print("Precio y stock deben ser enteros.")
            continue

        if not validar_codigo(codigo, inventario):
            print("Código inválido o ya existe.")
        elif not validar_titulo(titulo):
            print("Título inválido.")
        elif not validar_plataforma(plataforma):
            print("Plataforma inválida.")
        elif not validar_genero(genero):
            print("Género inválido.")
        elif not validar_clasificacion(clasificacion):
            print("Clasificación inválida.")
        elif not validar_multiplayer(multiplayer):
            print("Valor de multiplayer inválido.")
        elif not validar_editor(editor):
            print("Editor inválido.")
        elif not validar_precio(precio):
            print("Precio inválido.")
        elif not validar_stock(stock):
            print("Stock inválido.")
        else:

            multi = multiplayer == "s"

            if agregar_juego(codigo.upper(), titulo, plataforma,
                             genero, clasificacion,
                             multi, editor,
                             precio, stock,
                             juegos, inventario):
                print("Juego agregado")
            else:
                print("El código ya existe")

    
    elif opcion == 5:

        codigo = input("Ingrese código del juego: ")

        if eliminar_juego(codigo, juegos, inventario):
            print("Juego eliminado")
        else:
            print("El código no existe")

print("Programa finalizado.")