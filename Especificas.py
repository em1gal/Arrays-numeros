# 2

def positivos_negativos_lista(lista:list)->float:
    positivos = 0
    negativos = 0

    for i in lista:
        if i < 0:
            negativos += 1
        elif i > 0:
            positivos += 1

    return positivos, negativos


# 3 

def suma_pares_lista(lista:list)->float:
    suma = 0

    for i in lista:
        if i % 2 == 0:
            suma += i

    return suma 


# 4

def mayor_impar_lista(lista:list)->int:
    maximo = None

    for i in lista:
        if i % 2 == 1:
            if maximo == None or i > maximo:
                maximo = i
            
    return maximo

# 6

def pares_lista(lista:list)->list:
    pares = []

    for i in range(len(lista)):
         if lista[i] % 2 == 0:
            pares.append(lista[i])
        
    return pares
