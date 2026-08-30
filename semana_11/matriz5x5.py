matriz = [[0 for _ in range(5)] for _ in range(5)]
contador = 1
for i in range(5):
    for j in range(5):
        matriz[i][j] = contador
        contador += 1

print("\nMatriz resultante:")
for i in range(5):
    for j in range(5):
        print(matriz[i][j], end="\t")
    print()
