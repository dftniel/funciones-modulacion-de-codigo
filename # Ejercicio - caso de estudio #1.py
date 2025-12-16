# Caso de estudio #1. 

# ZONA DE FUNCIONES.


def preg_prod():
    prodc = int(input("¿Que producto lleva? : "))
    return prodc

def cantd():
    cantid = int(input("¿Cuantos pedidos son? : "))
    return cantid

def procs(cantid):
    ttal = 0
    cnt = 0   
    for n in range(cantid):
        print("Calificacion del pedido: ")
        cal = int(input("Del 1 al 5? "))  
        if cal > 5:
            cal = 5
        if cal < 1:
            cal = 1
        if cal == 5:
            print("Sobresaliente.")  
        ttal = ttal + cal
        cnt = cnt + 1
    return ttal, cnt

def calcular(ttal, cnt):
    if cnt > 0:
        prom = ttal / cnt
    else:
        prom = 0
    return prom

def imprimir_rslt(prom):
    print("El promedio es de:", prom)

# CÓDIGO PRINCIPAL.

prodc = preg_prod() # Con esta función pregunto que producto desea llevar el cliente.  

cant = cantd() #  Con esta función pregunto cuál es la cantidad de pedidos.

total, cont = procs(cant) # Con esta función proceso la calificación del pedido. 

prom = calcular(total, cont) # Con esta función calculo el promedio. 

imprimir_rslt(prom) # Con esta función muestro el resultado al cliente. 
