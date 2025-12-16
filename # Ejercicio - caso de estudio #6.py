# Caso de estudio #6. 

# ZONA DE FUNCIONES.


def pedir_cpu():
    cpu = float(input("Uso de CPU: "))
    return cpu

def procesar_cpu():
    alerts = 0
    medics = 0
    uso = pedir_cpu()

    while uso >= 0:
        medics = medics + 1
        if uso > 90:
            print("PELIGRO: Uso crítico.")

            alerts = alerts + 1
        uso = pedir_cpu()
    return alerts, medics

def imprslt_cpu(alerts, medics):

    print("Total de mediciones:", medics)
    print("Peligro critico.", alerts)


# CÓDIGO PRINCIPAL.

alerts, medics = procesar_cpu() # Con esta función realizo los procedimientos correspondientes de acuerdo a la respuesta que doy del cpu del cliente.

imprslt_cpu(alerts, medics) # Con esta función muestro el resultado final del procedimiento según los datos insertados.