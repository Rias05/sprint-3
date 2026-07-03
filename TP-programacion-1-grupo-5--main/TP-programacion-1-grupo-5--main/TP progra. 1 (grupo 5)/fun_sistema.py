import json
from validaciones import *
from datetime import date
from fun_menu_usuario import *
from fun_usuario_admin import *

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\archivo_usuarios.json", "r") as archivo_json:
    usuarios_py = json.load(archivo_json)

def mostrar_menu():
    
    print("\n===== ARCADE =====")
    print("1- Registrarse")
    print("2- Iniciar sesión")
    print("3- Salir")

def iniciar_sesion(lista:list) -> dict:
    mail = input("Ingrese mail: ")
    password = input("Ingrese contraseña: ")
    validado = False
    retorno = None
    for i in range(len(lista)):
        if mail == usuarios_py[i]["mail"] and password == usuarios_py[i]["password"]:
                validado = True
                retorno = usuarios_py[i]
    if validado:
        print(" USUARIO ENCONTRADO")
    else:
        print("USUARIO NO ENCONTRAD")
    return retorno

def registro(lista:list):
    nuevo_usuario = {
    "id": max(usuario["id"] for usuario in usuarios_py) + 1,
    "mail": input("Ingrese su mail: "),
    "password": input("Ingrese una contraseña: "),
    "rol": "jugador",
    "nombre": get_string("Ingrese nombre: ","error, Ingrese nombre: ",1000),
    "apellido": get_string("Ingrese apelliido: ","error, Ingrese apellido: ",1000),
    "edad": validar_ingreso_rangoint(1,100,"ingrese su edad:"),
    "nacionalidad": get_string("Ingrese nacionalidad: ","error, Ingrese nacionalidad: ",1000),
    "dni": validar_ingreso_rangoint(1000000, 99999999,"Ingrese DNI: "),
    "fecha_registro": date.today().isoformat(),
    "activo": True
    }
    
    lista.append(nuevo_usuario)
    with open("TP progra. 1 (grupo 5)\archivo_usuarios.json", "w") as archivo_json:
        json.dump(usuarios_py, archivo_json)

def main():

    opcion = 0

    while opcion != 3:

        mostrar_menu()

        #opcion = int(input("Ingrese una opción: "))
        opcion = validar_ingreso_rangoint(1,3,"Ingrese una opción: ")

        if opcion == 1:

            registro(usuarios_py)

        elif opcion == 2:
            usuario = iniciar_sesion(usuarios_py)
            

            if usuario is None:
                continue

            if usuario["rol"] == "admin":

                menu_admin()

            elif usuario["rol"] == "jugador":

                menu_jugador(usuario)

        elif opcion == 3:

            print("Saliendo del sistema")

        else:

            print("Opción inválida")

print(main())