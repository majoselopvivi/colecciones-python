a = [1, 2, 3]
b = [4, 5, 6]

producto = 0
for i in range (len(a)):
    producto += a[i] * b[i]
    print("Producto escalar=", producto)
