import pickle, sys, os, random

ARCHIVO = "tickets.dat"

def limpiarTerminal(): 
    os.system("cls")

def cargarTickets():
    if os.path.isfile(ARCHIVO):
        with open(ARCHIVO, "rb") as f:
            return pickle.load(f)
    else:
        return {}
    
def guardarTickets():
    with open(ARCHIVO, "wb") as f:
        pickle.dump(tickets, f)

tickets = cargarTickets()

def generar_ticket():
    while True:
        print("\nIngrese los datos para Generar un nuevo Ticket")
        nombre = input("Ingrese su Nombre: ")
        sector = input("Ingrese su Sector: ")
        asunto = input("Ingrese Asunto: ")
        mensaje = input("Ingrese un Mensaje: ")

        numero = random.randint(1000, 9999)

        tickets[numero] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "mensaje": mensaje
        }

        guardarTickets()

        print("\n" + "="*49)
        print("         Se generó el siguiente Ticket")
        print("="*49)
        print(f"   Su nombre: {nombre}     N°Ticket: {numero}")
        print(f"   Sector: {sector}")
        print(f"   Asunto: {asunto}")
        print(f"\n   Mensaje: {mensaje}")
        print("\n   Recuerdar su número de Ticket")
        print("="*49)

        nuevo = input("\nDesea generar un nuevo Ticket? (s/n): ").lower()
        if nuevo != "s":
            return


def leer_ticket():
    while True:
        print("\nTickets guardados")
        try:
            numero = int(input("Ingrese el número de Ticket: "))
        except ValueError:
            print("Debe ingresar un número válido.")
            continue

        if numero in tickets:
            dato = tickets[numero]
            print("\n" + "="*49)
            print("                N°Ticket: {numero}")
            print("="*49)
            print(f"   Nombre: {dato['nombre']}")
            print(f"   Sector: {dato['sector']}")
            print(f"   Asunto: {dato['asunto']}")
            print(f"\n   Mensaje: {dato['mensaje']}")
            print("="*49)
        else:
            print("No existe un ticket con ese número.")

        otro = input("\n¿Desea leer otro Ticket? (s/n): ").lower()
        if otro != "s":
            return


def menu():
    while True:
        print("\nHola bienvenido al sistema de Tickets")
        print("1 - Generar un Nuevo Ticket")
        print("2 - Leer un Ticket")
        print("3 - Salir")
        opcion = input("Seleccione: ")

        if opcion == "1":
            generar_ticket()
        elif opcion == "2":
            leer_ticket()
        elif opcion == "3":
            salir = input("¿Está seguro que desea salir? (s/n): ").lower()
            if salir == "s":
                print("Programa finalizado.")
                break
        else:
            print("Opción inválida, intente nuevamente.")

menu()
