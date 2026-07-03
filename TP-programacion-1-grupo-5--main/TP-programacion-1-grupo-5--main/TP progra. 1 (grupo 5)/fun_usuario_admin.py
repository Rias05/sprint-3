import json
from fun_estadísticas import menu_estadisticas
from validaciones import *

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\archivo_usuarios.json", "r") as archivo_json:
    usuarios_py = json.load(archivo_json)


def leer_json(ruta:str):


    
    with open(ruta, "r", encoding="utf-8") as archivo:
        personajes = json.load(archivo)

    return personajes


def escrbir_json(ruta:str, datos ):

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii = False)






def modificar_usuario(lista:list) -> None:

    id_buscar = validar_ingreso_rangoint(1, 1000, "Ingrese el ID del usuario: ")
    encontrado = False

    for i in range(len(lista)):

        if lista[i]["id"] == id_buscar:
            encontrado = True

            print("1- Mail")
            print("2- Contraseña")
            print("3- Nombre")
            print("4- Apellido")
            print("5- Edad")
            print("6- Nacionalidad")
            print("7- DNI")
            print("8- Rol")

            opcion = validar_ingreso_rangoint(1, 8, "Ingrese una opción: ")

            if opcion == 1:
                lista[i]["mail"] = input("Nuevo mail: ")

            elif opcion == 2:
                lista[i]["password"] = input("Nueva contraseña: ")

            elif opcion == 3:
                lista[i]["nombre"] = get_string("Ingrese nombre: ", "Error, ingrese nombre: ", 1000)

            elif opcion == 4:
                lista[i]["apellido"] = get_string("Ingrese apellido: ", "Error, ingrese apellido: ", 1000)

            elif opcion == 5:
                lista[i]["edad"] = validar_ingreso_rangoint(1, 100, "Ingrese su edad: ")

            elif opcion == 6:
                lista[i]["nacionalidad"] = get_string("Ingrese nacionalidad: ", "Error, ingrese nacionalidad: ", 1000)

            elif opcion == 7:
                lista[i]["dni"] = validar_ingreso_rangoint(1000000, 99999999, "Ingrese DNI: ")

            elif opcion == 8:
                lista[i]["rol"] = input("Nuevo rol (admin/jugador): ")

            print("USUARIO MODIFICADO CORRECTAMENTE")
            break

    if  encontrado == False:
        print("USUARIO NO ENCONTRADO")

def eliminar_usuario(lista:list,clave:str, dato)->None:

    
    encontrado = False

    for i in range(len(lista)):

        if lista[i][clave] == dato:
            encontrado = True
            usuario = i
            print("ELIMINADO CORRECTAMENTE")
            break
    
    
    if encontrado == False:
        print(" NO FUE ENCONTRADO")
    else:
        lista.pop(usuario)



def menu_admin():
    usuarios_py = leer_json("TP progra. 1 (grupo 5)/archivo_usuarios.json")

    opcion = 0

    while opcion != 4:

        print("\n--- MENU ADMINISTRADOR ---")
        print("1- Ver estadísticas")
        print("2- Modificar usuario")
        print("3- Eliminar usuario")
        print("4- Cerrar sesión")

        opcion = validar_ingreso_rangoint(1, 4, "Ingrese una opción: ")

        if opcion == 1:
            menu_estadisticas(usuarios_py)

        elif opcion == 2:
            modificar_usuario(usuarios_py)

        elif opcion == 3:
            id_buscar = validar_ingreso_rangoint(0,1000,"Ingrese el ID del usuario a eliminar: ")
            eliminar_usuario(usuarios_py,"id",id_buscar)


        elif opcion == 4:
            escrbir_json("TP progra. 1 (grupo 5)/archivo_usuarios.json",usuarios_py)
            print("Sesión cerrada")