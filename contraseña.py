import secrets, string, sys,os

def limpiarTerminal(): 
    os.system("cls")

diccionario = {
    'letras': string.ascii_letters,
    'numeros': string.digits,
    'caracteres': string.punctuation
}

def generar_password(longitud, tipos):
    password = ""
    contador = 0
    while contador < longitud:
        conjunto = ""
        i = 0
        while i < len(tipos):
            conjunto += diccionario[tipos[i]]
            i += 1
        
        password += secrets.choice(conjunto)
        contador += 1
    return password

def menu():
    print("-------------WELCOME-------------")
    print("   Generador de Contraseñas V0.1")
    print("--------------(•o•)--------------\n")
    print("Seleccione una de las siguientes opciones:\n")
    print("1. Solo Letras")
    print("2. Solo Números")
    print("3. Letras y Números")
    print("4. Letras, Números y Caracteres")
    print("0. Salir")

limpiarTerminal()  
menu()   

opcion = input("\nEscriba la opción seleccionada: ")

longitud = int(input("Longitud de la contraseña: "))

if opcion == "1":
 tipos = ['letras']
elif opcion == "2":
    tipos = ['numeros']
elif opcion == "3":
    tipos = ['letras', 'numeros']
elif opcion == "4":
    tipos = ['letras', 'numeros', 'caracteres']
elif opcion == "0":
    print("Saliendo del programa")
    sys.exit()
else:
    print("Opción inválida")
    sys.exit()

password = generar_password(longitud, tipos)
print("\nContraseña generada:", password)