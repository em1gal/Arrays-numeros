from Array_Generales import crear_lista
from Array_Generales import cargar_lista
from Array_Generales import posicion_lista
from Array_Generales import posiciones_impares
from Especificas import positivos_negativos_lista
from Especificas import suma_pares_lista
from Especificas import mayor_impar_lista
from Especificas import pares_lista

opcion = 0
datos_cargados = False

while opcion != 8:
    print("Menu")
    print("1. ingresar datos")
    print("2. cantidad positivos y negativos")
    print("3. suma de los numeros pares")
    print("4. mayor numero impar")
    print("5. lista de numeros ingresados")
    print("6. lista de numeros pares")
    print("7. lista de numeros en posiciones impares")
    print("8. Salir")

    opcion = int(input("Seleccione una opcion: "))

    match opcion:
        case 1:
          numeros = crear_lista(10)
          cargar_lista(numeros, "ingrese un numero: ")
          datos_cargados = True

        case 2:
            if datos_cargados:
                positivos, negativos = positivos_negativos_lista(numeros)
                print("Positivos:", positivos)
                print("Negativos:", negativos)

            else:
                print("Primero debe ingresar datos")

        case 3:
            if datos_cargados:
                suma = suma_pares_lista(numeros)
                print(suma)

            else:
                print("Primero debe ingresar datos")

        case 4:
            if datos_cargados:
                mayor = mayor_impar_lista(numeros)
                print(mayor)

            else:
                print("Primero debe ingresar datos")

        case 5:
            if datos_cargados:
                posicion_lista(numeros)

            else:
                print("Primero debe ingresar datos")
        
        case 6:
            if datos_cargados:
                pares = pares_lista(numeros)
                print(pares)

            else:
                print("Primero debe ingresar datos")
        
        case 7:
            if datos_cargados:
                impares = posiciones_impares(numeros)
                print(impares)

            else:
                print("Primero debe ingresar datos")

        case 8:
            print("fin del programa")