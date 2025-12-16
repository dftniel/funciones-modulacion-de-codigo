# Caso de estudio #7

# ZONA DE FUNCIONES.

def pedir_venta():
    vent = float(input("Inserte el monto de venta del vendedor: "))
    return vent

def procesar_ventas():
    meta = 5000
    cumpds = 0
    total = 0
    vent = pedir_venta()

    while vent > 0:
        total = total + 1
        if vent >= meta:
            cumpds = cumpds + 1
            print("Meta cumplida.")
        vent = pedir_venta()

    return cumpds, total

def mostrar_ventas(cumpds, total):

    print("Los vendedores con meta cumplida son:", cumpds)
    print("Total de vendedores procesados:", total)

# CÓDIGO PRINCIPAL.

cumpds, total = procesar_ventas() # Con esta función proceso las ventas para saber quiénes cumplen la meta y quién no

mostrar_ventas(cumpds, total) # Con esta función doy resultado final, y muestro quiénes cumplieron la meta y cuántos vendedores se procesaron en total.