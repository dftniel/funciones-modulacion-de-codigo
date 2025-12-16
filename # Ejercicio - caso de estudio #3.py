# Caso de estudio #3. 

# ZONA DE FUNCIONES.


def solicitar():
 solct = input("Tipo D deposito R retiro o FIN: ")
 return solct

def monto_c():
    montt = float(input("mont "))
    return montt

def procesar():

    saldo = 1000
    trans = 0
    tipo = solicitar()

    while tipo != "FIN":
        if tipo == "D":
            m = monto_c()

            saldo = saldo + m
            trans = trans + 1
        else:
            if tipo == "R":
                m = monto()
                if saldo - m >= 0:
                    saldo = saldo - m
                    trans = trans + 1
                else:
                    print("Saldo insuficiente.")
            else:
                print("No válido.")

        tipo = solicitar()
    return saldo, trans
def imprimir(saldo, trans):

    print("El saldo final es:", saldo)
    print("Transacciones validas:", trans)

# CÓDIGO PRINCIPAL.

saldo, trans = procesar() # Con esta función realizo la operación que le dará respuesta al cliente de acuerdo a lo que haga.

imprimir(saldo, trans) # Con esta función muestro el resultado al cliente dependiendo de lo que haya realizado. 

