a = [
    [1, 2],
    [3, 4]
]
b = [
    [5, 6],
    [7, 8]
]

resultado = []

for i in range (len(a)):
    fila = []
    for j in range (len(a[i])):
        suma = a[i][j] + b[i][j]
        fila.append(suma)

    resultado.append(fila)
print(resultado)
