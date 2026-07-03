import json
import funciones_ruleta
import datos_ruleta
import apuestas

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\archivo_usuarios.json", "r") as archivo_json:
    usuarios_py = json.load(archivo_json)

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\puntajes.json", "r") as archivo2_json:
    puntajes_py = json.load(archivo2_json)

def mostrar_puntaje(usuario:dict, puntajes)-> None:
    encontrado = False
    for i in range(len(puntajes)):
        if puntajes[i]["id"] == usuario["id"]:
            encontrado = True
            print("Puntaje:", puntajes[i]["puntaje"])
    if encontrado == False:

        print("El usuario no tiene puntaje registrado.")
def mostrar_datos(usuario:dict) ->dict :

    print(f"ID: {usuario['id']}")
    print(f"Nombre: {usuario['nombre']}")
    print(f"Apellido: {usuario['apellido']}")
    print(f"Edad: {usuario['edad']}")
    print(f"Nacionalidad: {usuario['nacionalidad']}")
    print(f"DNI: {usuario['dni']}")
    print(f"Fecha registro: {usuario['fecha_registro']}")

def menu_jugador(usuario):

    opcion = 0

    while opcion != 5:

        print("\n--- MENU JUGADOR ---")
        print("1- Ver datos personales")
        print("2- Jugar ruleta")
        print("3- Jugar juego 2")
        print("4- Ver puntajes")
        print("5- Cerrar sesión")

        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            mostrar_datos(usuario)

        elif opcion == 2:
            funciones_ruleta.ruleta()

        elif opcion == 3:
            print("No existe")

        elif opcion == 4:
            mostrar_puntaje(usuario,puntajes_py)

        elif opcion == 5:
            print("Sesión cerrada")
