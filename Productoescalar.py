listaA = list(map(int, input("Lista A: ").split()))
listaB = list(map(int, input("Lista B: ").split()))
producto = 0
for i in range(len(listaA)):
    producto += listaA[i] * listaB[i]
print("Producto escalar =", producto)