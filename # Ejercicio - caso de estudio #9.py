# Caso de estudio #9.

# ZONA DE FUNCIONES. 

def pedir_vendido():
    vendd = int(input("Cantidad vendida el día de hoy: "))
    return vendd

def procs_inventario():
    stock = 50
    punto = 10

    vendd = pedir_vendido()

    while vendd >= 0:
        stock = stock - vendd

        if stock <= punto:
            print("Aviso: Se requiere un re-stock urgente.")
            break

        vendd = pedir_vendido()

    return stock

def imprslt_inventario(stock):
    print("Stock final:", stock)

# CÓDIGO PRINCIPAL. 

vendd = pedir_vendido() # Con esta función le solicito al cliente que inserte la cantidad que se vendió el día de hoy.

stock = procs_inventario() # Con esta función calculo cuál es el stock que hay de acuerdo a la respuesta del cliente al programa.

imprslt_inventario(stock) # Con esta función le muestro al cliente el stock actual.