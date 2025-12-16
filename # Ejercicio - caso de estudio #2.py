# Caso de estudio #2.

# ZONA DE FUNCIONES. 

def solicitar_codigo():
    code = input("Inserte su codigo de identificacion: ")
    return code

def confirmar_codigo(code, codigo_spl):
    if code == codigo_spl:
        return True
    
    else:
        return False
def proceso_accs():
    
    codigo_spl = "1234"
    perm = 0
    deneg = 0
    while True:
        code = solicitar_codigo()

        if code == "Salir": 
            break
        if confirmar_codigo(code, codigo_spl):

            print("Acceso permitido.")
            perm = perm + 1
        else:
            print("Acceso denegado.")
            deneg = deneg + 1
    return perm, deneg
def imprimir_rslt(perm, deneg):

    print("Acceso permitido", perm)
    print("Acceso denegado", deneg)

# CÓDIGO PRINCIPAL.

perm, deneg = proceso_accs() # Con esta función se realiza el procedimiento de "verificación" por así decir. 

imprimir_rslt(perm, deneg) # Con esta función le muestro el resultado al cliente. 
