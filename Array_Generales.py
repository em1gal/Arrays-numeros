# 1

def crear_lista(tamanio: int, elemento_base: any = 0) -> list:
    return [elemento_base] * tamanio  

def cargar_lista(lista: list, oracion: str) -> None:

    for i in range(len(lista)):
        valor = int(input(oracion))
        while valor < -1000 or valor > 1000:
            valor = int(input("valor no valido. ingrese otro valor: "))
        lista[i] = valor

# 5

def posicion_lista(lista:list)->list:

    for i in range(len(lista)):
            print(lista[i])


# 7

def posiciones_impares(lista: list) -> list:
    impares = []

    for i in range(len(lista)):
        if i % 2 == 1:
            impares.append(lista[i])

    return impares
