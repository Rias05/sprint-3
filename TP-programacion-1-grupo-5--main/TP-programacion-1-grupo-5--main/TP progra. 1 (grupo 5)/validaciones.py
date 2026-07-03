def validar_numeroint(cadena:str) ->bool:
    '''    
    recorre cada carácter de la cadena, verifica que cada carácter esté entre 0 y 9
    si encuentra letras o símbolos devuelve False

    Parámetro:
    cadena -> texto ingresado por el usuario

    
    Retorna:
        True  si todos los caracteres son números
        False  si hay caracteres qque no vann

    
    '''

    retorno = True
    if cadena == '':
        retorno = False

    for i in range(len(cadena)):

        if cadena[i] == "" or cadena[i] < "0" or cadena[i] > "9":

            retorno = False

    return retorno

#print(validar_numeroint(""))


def validar_float(cadena:str)->bool:
    '''
    la funcion Valida que una cadena contenga únicamente números
    args:
        cadena; texto ingresado por el usuario con el que evaluamos 
    returns:
        True si el número es valido:
        False si contiene caracteres inválidos
        
    
    '''

    retorno = True
    punto = 0
    if cadena == '':
        retorno = False

    for i in range(len(cadena)):

        if cadena[i] == ".":

            punto += 1

        elif   cadena[i] < "0" or cadena[i] > "9":

            retorno = False

    if punto > 1:

        retorno = False

    return retorno


def validar_ingreso_rangoint(min:int,max:int,mensaje:str)->int:

    opcion = input(mensaje + f" ({min}-{max}): ")

    while validar_numeroint(opcion) == False or int(opcion) < min or int(opcion) > max:

        opcion = (input("ERRORr!! " + mensaje + f" ({min}-{max}): "))
    opcion = int(opcion)


    return opcion

#print(validar_ingreso_rangoint(1,1000,"ingrese un numero:"))

def validar_ingreso_rangofloat(min:int,max:int,mensaje:str)->float:
    '''
    Parámetros:
    min -> valor mínimo permitido
    max -> valor máximo permitido
    mensaje -> texto que verá el usuario al pedir el dato



    pedimos un dato por input validemos que este entre los rangos que nos pide y validamos con funcion validarnumeroint()
    

    retorna el dato función retorna el dato casteado a float
    '''

    opcion = input(mensaje + f" ({min}-{max}): ")

    while validar_numeroint(opcion) == False or float(opcion) < min or float(opcion) > max:

        opcion = (input("ERRORr!! " + mensaje + f" ({min}-{max}): "))
    opcion = float(opcion)


    return opcion

def validar_str(cadena:str)->bool:
    '''
    
    Verifica que una cadena contenga únicamente letras.

    Args: 
        cadena: texto ingresado por el usuario.
        
    Returns: 
        True si contiene solo letras
        False si contiene números o símbolos

    '''



    retorno = False
    if cadena =='':
        retorno = False

    for i in range(len(cadena)):

        if (cadena[i] >= "A" and cadena[i] <= "Z") or (cadena[i] >= "a" and cadena[i] <= "z"): 

            retorno = True
        else:
            retorno = False

        

    return retorno



def get_string(mensaje:str, error_mensaje:str ,reintentos:int)-> str| None:

    '''
    Verifica que una cadena contenga únicamente letras. 
    Args: 
        cadena: texto ingresado por el usuario
    Returns: 
        True si contiene solo letrass
        False si contiene números o símbolos

    
    
    '''
    
    retorno =""
    contador=0
    pido_string=input(mensaje)
    valido_caracteres = validar_str(pido_string)
    bandera = True
    
    while bandera:

        if  valido_caracteres == False or len(pido_string) > 20   :
            
            pido_string = input(error_mensaje)
            valido_caracteres = validar_str(pido_string)
            contador+=1

        else:
            retorno = pido_string
            #print("guardado")
            
            bandera = False
        
        if contador == reintentos:
            
            retorno = None
            bandera = False
    return retorno
#get_string("ingrse nombre","error, ingrese nombre nuevamnte: ", 10000)

