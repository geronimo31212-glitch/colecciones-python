x = int(input("Ingrese x: "))
y = int(input("Ingrese y: "))
coordenada = (x, y)
if 0 <= coordenada[0] <= 10 and 0 <= coordenada[1] <= 10:
    print("Dentro del rango")
else:
    print("Fuera del rango")
    