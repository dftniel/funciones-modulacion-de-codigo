# Caso de estudio #9.

# ZONA DE FUNCIONES.

def pedir():
    hrs = int(input("Horas extra trabajadas: "))
    return hrs

def procesar():
    total = 0
    emp = 0
    hrs = pedir()
    
    while hrs >= 0:
        if hrs > 5:
            bono = hrs * 15
            total = total + bono
            emp = emp + 1
        else:
            if hrs > 0:
                bono = hrs * 10
                total = total + bono
                emp = emp + 1
        hrs = pedir()
    return total, emp
def imprimir(total, emp):

    print("Bonificacion total:", total)

    print("Empleados con bonificación:", emp)

# CÓDIGO PRINCIPAL. 

total, emp = procesar() # Con esta función se calcula la bonificación que tiene el empleado por las horas extra trabajadas.

imprimir(total, emp) # Con esta función muestro el resultado del procedimiento. 