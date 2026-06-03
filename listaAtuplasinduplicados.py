elementos = input("Ingrese elementos separados por espacios: ").split()
tupla = tuple(set(elementos))
print(tupla)