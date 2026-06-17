turistas = {
    "001": ["John Doe", "Estados Unidos", "12-01-2024"],
    "002": ["Emily Smith", "Estados Unidos", "23-03-2024"],
    "012": ["Julian Martinez", "Argentina", "19-09-2023"],
    "014": ["Agustin Morales", "Argentina", "28-03-2024"],
    "005": ["Carlos Garcia", "Mexico", "10-05-2024"],
    "006": ["Maria Lopez", "Mexico", "08-12-2023"],
    "007": ["Joao Silva", "Brasil", "20-06-2024"],
    "003": ["Michael Brown", "Estados Unidos", "05-07-2023"],
    "004": ["Jessica Davis", "Estados Unidos", "15-11-2024"],
    "008": ["Ana Santos", "Brasil", "03-10-2023"],
    "010": ["Martin Fernandez", "Argentina", "13-02-2023"],
    "011": ["Sofia Gomez", "Argentina", "07-04-2024"]
}


def turistas_por_pais(pais):
    lista = []

    for turista in turistas.values():
        if turista[1].lower() == pais.lower():
            lista.append(turista[0])

    if lista:
        print(lista)
    else:
        print("No hay turistas de ese pais.")


def turistas_por_mes(mes):
    cantidad = 0

    for turista in turistas.values():
        mes_turista = int(turista[2].split("-")[1])

        if mes_turista == mes:
            cantidad += 1

    return round((cantidad * 100) / len(turistas), 1)


def eliminar_turista():
    nombre = input("Ingrese nombre del turista a eliminar: ")

    for codigo in turistas:
        if turistas[codigo][0].lower() == nombre.lower():
            del turistas[codigo]
            print("Turista eliminado con exito.")
            return

    print("Turista no encontrado. No se pudo eliminar.")


while True:

    print("MENU PRINCIPAL")
    print("1.Turistas por pais")
    print("2.Turista por mes")
    print("3.Eliminar turista")
    print("4.Salir")

    opcion = input("Ingrese una opcion: ")

    if opcion == "1":
        pais = input("Ingrese pais a buscar: ")
        turistas_por_pais(pais)

    elif opcion == "2":

        mes = int(input("Ingrese mes a buscar: "))

        while mes < 1 or mes > 12:
            print("Debe ingresar un valor entre 1 y 12. Inténtelo nuevamente.")
            mes = int(input("Ingrese mes a buscar: "))

        print("El número de turistas equivale al", {turistas_por_mes(mes)}, " % del total.")

    elif opcion == "3":
        eliminar_turista()

    elif opcion == "4":
        print("Programa terminado...")
        break

    else:
        print("Debe ingresar una opción válida!!")