# Determinar si un número es positivo, negativo o cero

# Crea una función llamada:analizar_numero(numero)

# La función debe:Recibir un número

# Determinar si el número es:

# positivo
# negativo
# cero

# Retornar un mensaje con el resultado.
# El programa principal debe:
# Pedir al usuario que ingrese un número.

# Llamar a la función analizar_numero.

# Mostrar el resultado con print. 

def analizar_numero(numero):
    if numero < 0:
        return "negativo"
    elif numero == 0:
        return "cero"
    else:
        return "positivo"

repetir = 1

while repetir == 1:
    num_usuario = int(input("Ingresa un número entero: "))
    
    resultado = analizar_numero(num_usuario)
    
    print(f"El número {num_usuario} es {resultado}.")
    
    repetir = int(input("\nPresiona 1 para repetir, otro número para salir: "))