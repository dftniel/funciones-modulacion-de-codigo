# Caso de estudio #5. 

# ZONA DE FUNCIONES. 

def pedir_precio():
    solit = float(input("Cuál es el precio del producto?: "))
    return solit

def pedir_cantidad():
    cant = int(input("¿Cuántas cantidades llevará?: "))
    return cant

def procesar_compra():
    subtotal = 0
    seguir = input("Añadir producto? (SI/NO): ")

    while seguir != "NO":
        solit = pedir_precio()

        cant = pedir_cantidad()

        subtotal = subtotal + (solit * cant)

        seguir = input("Añadir otro producto? (SI/NO): ")
    return subtotal
def calcular_descuento(subtotal):
    
    if subtotal > 1000:
        desc = subtotal * 0.10
    else:
        if subtotal > 500:
            desc = subtotal * 0.05
        else:
            desc = 0
    total = subtotal - desc
    return total, desc
def imprimir_total(total, desc):

    print("Descuento aplicado:", desc)

    print("Monto final a pagar:", total)

# CÓDIGO PRINCIPAL. 

subtotal = procesar_compra() # Con esta función interactúo con el cliente para saber cómo será su compra.

total, desc = calcular_descuento(subtotal) # Con esta función calculo lo correspondiente a la compra, en esta ocasión, descuentos. 

imprimir_total(total, desc) # Con esta función muestro el resultado final al cliente, en este caso, el monto final. 