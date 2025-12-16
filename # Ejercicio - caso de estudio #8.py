# Caso de estudio #8. 

# ZONA DE FUNCIONES. 

def pedir_edad():
    edad = int(input("Edad del participante: "))

    return edad

def procesar_edades():
    
    publico = 0
    suma_edades = 0
    total_personas = 0

    edad = pedir_edad()

    while edad != 0:
        total_personas = total_personas + 1
        suma_edades = suma_edades + edad

        if edad >= 25 and edad <= 45:
            publico = publico + 1
            print("Analizado dentro del público objetivo.")


        edad = pedir_edad()

    return publico, suma_edades, total_personas

def mostrar_edades(publico, suma_edades, total_personas):
    if total_personas > 0:
        promedio = suma_edades / total_personas
    else:
        promedio = 0

    print("Público objetivo:", publico)

    print("Promedio de edad:", promedio)

# CÓDIGO PRINCIPAL. 

edad = pedir_edad() # Con esta función le solicito la edad al cliente para llevar a cabo el proceso.

publico, suma_edades, total_personas = procesar_edades() # Con esta función realizo el procedimiento correspondiente. 

mostrar_edades(publico, suma_edades, total_personas) # Con esta función muestro el resultado al cliente. 