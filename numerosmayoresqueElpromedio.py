numeros = list(map(int, input("Ingrese los números separados por espacios: ").split()))
promedio = sum(numeros) / len(numeros)
mayores = []
for numero in numeros:
    if numero > promedio:
        mayores.append(numero)
print("Promedio:", promedio)
print("Mayores que el promedio:", mayores)