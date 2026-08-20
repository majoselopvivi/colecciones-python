a =[
    [1, 2, 3],
    [4, 5, 6]
]

transpuesta = []

for j in range (len(a[0])):
    fila = []

    for i in range (len(a)):
        fila.append(a[i][j])

    transpuesta.append(fila)
print(transpuesta)        