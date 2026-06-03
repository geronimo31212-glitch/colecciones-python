estudiantes = {}
cantidad = int(input("Cantidad de estudiantes: "))
for i in range(cantidad):
    nombre = input("Nombre: ")
    nota = float(input("Nota: "))
    estudiantes[nombre] = nota
promedio = sum(estudiantes.values()) / len(estudiantes)
print("Promedio general:", promedio)