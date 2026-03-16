# Sistema simple de cálculo de salario

# Una empresa paga a sus empleados según las horas trabajadas.

# Debes crear una función llamada:

# calcular_salario(horas, valor_hora)

# Reglas:

# Si trabaja hasta 40 horas, se paga normal

# Si trabaja más de 40 horas, las horas extra se pagan al doble

# La función debe:

# Calcular el salario total

# Retornar el resultado

# El programa principal debe:

# Pedir el nombre del empleado

# Pedir horas trabajadas

# Pedir valor por hora

# Llamar a la función

# Mostrar el salario final.

def calcular_salario(horas, valor_hora):
    if horas > 40:
        horas_extra = horas - 40
        salario = (40 * valor_hora) + (horas_extra * valor_hora * 2)
    else:
        salario = horas * valor_hora
    
    return salario

nombre = input("¿Cómo te llamas?: ")
horas_trabajadas = int(input("¿Cuántas horas trabajaste?: "))
pago_hora = int(input("¿Cuánto te pagan por hora?: "))

total = calcular_salario(horas_trabajadas, pago_hora)

print(f"Hola {nombre}, tu salario final es de: ${total}")