# Caso de estudio #4.

# ZONA DE FUNCIONES.

def pedir_unidades():
    unids = int(input("Inserte la cantidad de unidades del lote: "))

    return unids
def pedir_estado():
    stado = input("Estado (Tomando ""D"" como defectuosa y ""B"" como Bien) ")

    return stado
def procesar():
    
    defectuosas = 0
    bien = 0
    seguir = input("Digite ""PARAR"" para terminar o ""ENTER"" para continuar: ")

    while seguir != "PARAR":
        unids = pedir_unidades()

        contdor = 0
        while contdor < unids:
            stado = pedir_estado()

            if stado == "D":
                defectuosas = defectuosas + 1
            else:
                if estado == "B":
                    bien = bien + 1
                else:
                    print("Estado inválido.")
                    contador = contador - 1

            contador = contador + 1

        seguir = input("Digite ""PARAR"" para terminar o ""ENTER"" para continuar: ")

    return defectuosas, bien

def imprimir_rslt(defectuosas, bien):

    total = defectuosas + bien

    if total > 0:
        porcentaje = (defectuosas * 100) / total
    else:
        porcentaje = 0

    print("Defectuosas:", defectuosas)
    print("Bien:", bien)
    print("Porcentaje de defectuosas:", porcentaje)

# CÓDIGO PRINCIPAL. 

d, o = procesar() # Con esta función realizo el procedimiento correspondiente y además de ello continúo el programa hasta que el cliente desee terminarlo.

imprimir_rslt(d, o) # Con esta función muestro el resultado al cliente de todo el procedimiento. 
