import json
from validaciones import *
from fun_menu_usuario import mostrar_datos

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\archivo_usuarios.json", "r") as archivo_json:
    usuarios_py = json.load(archivo_json)


def mostrar_usuarios(lista:list)->None:
    for i in range(len(lista)):
        print("__________________________________________________\n"
            f"Id: {lista[i]['id']}\n"
            f"Mail: {lista[i]['mail']}\n"
            f"Rol: {lista[i]['rol']}\n"
            f"Nombre: {lista[i]['nombre']}\n"
            f"Apellido: {lista[i]['apellido']}\n"
            f"Edad: {lista[i]['edad']}\n"
            f"Nacionalidad: {lista[i]['nacionalidad']}\n"
            f"DNI: {lista[i]['dni']}\n"
            f"Fecha de registro: {lista[i]['fecha_registro']}\n"
            f"Activo: {lista[i]['activo']}")
def prom_edad(lista:list,clave:str):
    
    suma = 0
    for i in range(len(lista)):
        suma += usuarios_py[i][clave]
    prom = suma / len(usuarios_py)
    return prom

def cant_usuarios():
    return len(usuarios_py)

def buscar_nombre(nombre:str,lista:list,clave:str)->bool:

    existe = False

    for i  in  range(len(lista)):

        if lista[i][clave] == nombre:
            existe = True
            retorno = lista[i]
    if existe:
        print("existe el usuario")
    else:
        print("no existe el usuario")

    return retorno

def mayores_por_edad(lista:list, dato:int,clave):
    lista_mayores = []

    for i in range(len(lista)) :

        if lista [i][clave] > dato:
        
            lista_mayores.append( lista [i])

    return lista_mayores

def usuario_mas_viejo(lista:list, clave:str)->dict:

    viejo = usuarios_py[0][clave]

    for i in range(len(lista)):

        if usuarios_py[i][clave] > viejo:
            viejo = usuarios_py[i][clave]
            dicc = usuarios_py[i]

    return dicc

def usuario_mas_joven(lista:list,clave:str)->dict:
    joven = usuarios_py[0][clave]

    for i in range(1,len(lista)):

        if usuarios_py[i][clave] < joven:
            joven = usuarios_py[i][clave]
            dicc = usuarios_py[i]

    return dicc
    

def menu_estadisticas(lista_usuarios):

    opcion = 0

    while opcion != 8:
        print("\n--- ESTADISTICAS ---")
        print("1- Promedio de edad de los usarios")
        print("2- Usuario más joven")
        print("3- Usuario de mayor edad")
        print("4- Cantidad total de usuarios")
        print("5- Mostrar la cantidad de usuarios mayores de una edad determinada (por ejemplo, mayores de 18 años) ")
        print("6- Buscar usuario por nombre")
        print("7- Mostrar todos los usuarios")
        print("8- Volver")


        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:

            print("Promedio de edad:", prom_edad(lista_usuarios,"edad"))

        elif opcion == 2:
            print(f"Usuario más joven:")
            mostrar_datos(usuario_mas_joven(lista_usuarios,"edad"))

        elif opcion == 3:
            print(f"Usuario de mayor edad: ")
            mostrar_datos(usuario_mas_viejo(lista_usuarios,"edad"))
            
        elif opcion == 4:

            print("Cantidad total de usuarios:", cant_usuarios())

        elif opcion == 5:

            edad = validar_ingreso_rangoint(1,100,"ingrese su edad:")

            print("Cantidad:", len(mayores_por_edad(lista_usuarios,edad,"edad")))
            mostrar_usuarios(mayores_por_edad(lista_usuarios,edad,"edad"))


        elif opcion == 6:

            nombre = get_string("INGReSE NOMBRE: ","ERROR, INGRESE NUEVAMENTE EL NOMBRE: ",1000)

            busqueda = buscar_nombre(nombre,lista_usuarios,"nombre")
            mostrar_datos(busqueda)

        elif opcion == 7:

            mostrar_usuarios(usuarios_py)

        elif opcion == 8:

            print("Volviendo al menú administrador")

        else:

            print("Opción inválida")