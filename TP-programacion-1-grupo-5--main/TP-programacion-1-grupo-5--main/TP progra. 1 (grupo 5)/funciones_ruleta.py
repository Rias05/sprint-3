import random
import copy
import json
import datos_ruleta
from apuestas import *

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\puntajes.json", "r") as archivo_json:
    puntajes_json = json.load(archivo_json)

with open("C:\\Users\\patit\\Desktop\\TP-programacion-1-grupo-5--main\\TP-programacion-1-grupo-5--main\\TP progra. 1 (grupo 5)\\archivo_usuarios.json", "r") as archivo_json:
    usuarios_py = json.load(archivo_json)

mensaje_error = "ERROR. Ingreso invalido"

def ruleta():
    continuar = True
    while continuar == True:
        apuesta = copy.deepcopy(apuestas)
        print("Bienvenido a la ruleta, seleccione una opcion: \n1-Iniciar juego \n0-Salir \n")
        menu_ruleta = int(input())
        while menu_ruleta < 0 or menu_ruleta > 1:
            print(mensaje_error)
            menu_ruleta = int(input())
        
        if menu_ruleta == 1:
            ruleta2(apuesta)
        else:
            continuar = False
            print("Gracias por jugar")
            return

def ruleta2(apuesta):
    menu_ruleta = 10

    while menu_ruleta != 6:
        print(f"Usted tiene {apuesta['puntos']}p, seleccione entre los distintos juegos: \n1-Colores (apuesta minima: 50p, ganancia: 1/1) \n2-Mitades (apuesta minima: 50p, ganancia: 1/1) \n3-Par/impar (apuesta minima: 50p, ganancia: 1/1) \n4-Docenas (apuesta minima: 30p, ganancia: 1/2) \n5-Numero individual (apuesta minima: 1p, ganancia: 1/35) \n6-Girar ruleta \n")
        menu_ruleta = int(input())
        while menu_ruleta < 1 or menu_ruleta > 6:
                print(mensaje_error)
                menu_ruleta = int(input())

        match menu_ruleta:
            case 1:
                juego = "color"
                jugada = "rojo"
                jugada2 = "negro"
                mitad_ruleta(juego, apuesta, jugada, jugada2)

            case 2:
                juego = "mitad"
                jugada = "baja"
                jugada2 = "alta"
                mitad_ruleta(juego, apuesta, jugada, jugada2)

            case 3:
                par_impar(apuesta)

            case 4:
                docena(apuesta)

            case 5:
                num(apuesta)

            case 6:
                girar_ruleta(apuesta)
                fin_ruleta(apuesta)
                return

def mitad_ruleta(juego, apuesta, jugada, jugada2):
    apuesta_minima = 50
    if apuesta["puntos"] < apuesta_minima:
        print("No tiene puntos suficientes para apostar")
        return
    print(f"Seleccione {juego}: \n1-{jugada} \n2-{jugada2} \n")
    menu_jugada = int(input())
    while menu_jugada < 1 or menu_jugada > 2:
        print(mensaje_error)
        menu_jugada = int(input())

    print("¿Cuanto desea apostar? (apuesta minima 50p) \n")
    pozo_jugada = int(input())
    while pozo_jugada < 50 or pozo_jugada > apuesta["puntos"]:
        print(mensaje_error)
        pozo_jugada = int(input())

    match menu_jugada:
        case 1:
            apuesta[juego+"_"+jugada] = [True, pozo_jugada, 2]
            apuesta["puntos"] -= pozo_jugada
        case 2:
            apuesta[juego+"_"+jugada2] = [True, pozo_jugada, 2]
            apuesta["puntos"] -= pozo_jugada

def par_impar(apuesta):
    apuesta_minima = 50
    if apuesta["puntos"] < apuesta_minima:
        print("No tiene puntos suficientes para apostar")
        return
    print(f"Seleccione par o impar: \n1-Par \n2-Impar \n")
    menu_jugada = int(input())
    while menu_jugada < 1 or menu_jugada > 2:
        print(mensaje_error)
        menu_jugada = int(input())

    print("¿Cuanto desea apostar? (apuesta minima 50p) \n")
    pozo_jugada = int(input())
    while pozo_jugada < 50 or pozo_jugada > apuesta["puntos"]:
        print(mensaje_error)
        pozo_jugada = int(input())

    match menu_jugada:
        case 1:
            apuesta["par"] = [True, pozo_jugada, 2]
            apuesta["puntos"] -= pozo_jugada
        case 2:
            apuesta["impar"] = [True, pozo_jugada, 2]
            apuesta["puntos"] -= pozo_jugada

def docena(apuesta):
    apuesta_minima = 30
    if apuesta["puntos"] < apuesta_minima:
        print("No tiene puntos suficientes para apostar")
        return
    print(f"Seleccione una docena: \n1-1ra docena \n2-2da docena \n3-3ra docena")
    menu_jugada = int(input())
    while menu_jugada < 1 or menu_jugada > 3:
        print(mensaje_error)
        menu_jugada = int(input())

    print("¿Cuanto desea apostar? (apuesta minima 30p) \n")
    pozo_jugada = int(input())
    while pozo_jugada < 30 or pozo_jugada > apuesta["puntos"]:
        print(mensaje_error)
        pozo_jugada = int(input())

    match menu_jugada:
        case 1:
            apuesta["docena_1"] = [True, pozo_jugada, 3]
            apuesta["puntos"] -= pozo_jugada
        case 2:
            apuesta["docena_2"] = [True, pozo_jugada, 3]
            apuesta["puntos"] -= pozo_jugada
        case 3:
            apuesta["docena_3"] = [True, pozo_jugada, 3]
            apuesta["puntos"] -= pozo_jugada

def num(apuesta):
    apuesta_minima = 1
    if apuesta["puntos"] < apuesta_minima:
        print("No tiene puntos suficientes para apostar")
        return
    print(f"Seleccione un numero entre el 0 y el 36: \n")
    menu_jugada = int(input())
    while menu_jugada < 0 or menu_jugada > 36:
        print(mensaje_error)
        menu_jugada = int(input())

    print("¿Cuanto desea apostar? (apuesta minima 1p) \n")
    pozo_jugada = int(input())
    while pozo_jugada < 1 or pozo_jugada > apuesta["puntos"]:
        print(mensaje_error)
        pozo_jugada = int(input())

    apuesta["numero"] = [True, pozo_jugada, 36, menu_jugada]
    apuesta["puntos"] -= pozo_jugada

def girar_ruleta(apuesta):
    numero_ruleta = random.randint(0,36)
    num_ganador = datos_ruleta.datos_ruleta[numero_ruleta]
    print(f"El numero que salio fue: {num_ganador}")

    variable = ["color_rojo", "color_negro", "mitad_alta", "mitad_baja", "docena_1", "docena_2", "docena_3", "numero"]
    for i in range(len(variable)):
        if apuesta[variable[i]][0] == True:
            apuesta[variable[i]][1] *= apuesta[variable[i]][2]

    if num_ganador["num"] == apuesta["numero"][3]:
        apuesta["puntos"] += apuesta["numero"][1]

    if num_ganador["color"] == "rojo":
        apuesta["puntos"] += apuesta["color_rojo"][1]

    if num_ganador["color"] == "negro":
        apuesta["puntos"] += apuesta["color_negro"][1]

    if num_ganador["mitad"] == "alta":
        apuesta["puntos"] += apuesta["mitad_alta"][1]

    if num_ganador["mitad"] == "baja":
        apuesta["puntos"] += apuesta["mitad_baja"][1]

    if num_ganador["par"] == True:
        apuesta["puntos"] += apuesta["par"][1]

    if num_ganador["par"] == False:
        apuesta["puntos"] += apuesta["impar"][1]

    if num_ganador["docena"] == 1:
        apuesta["puntos"] += apuesta["docena_1"][1]

    if num_ganador["docena"] == 2:
        apuesta["puntos"] += apuesta["docena_2"][1]

    if num_ganador["docena"] == 3:
        apuesta["puntos"] += apuesta["docena_3"][1]
    
    if num_ganador["num"] == apuesta["numero"][3]:
        apuesta["puntos"] += apuesta["numero"][1]

def fin_ruleta(apuesta):
    print("¿Desea continuar apostando (1) o quiere salir (0)?")
    fin = int(input())
    while fin < 0 or fin > 1:
        print(mensaje_error)
        fin = int(input())
        
    if fin == 1:
        ruleta2(apuesta)
    else:
        return