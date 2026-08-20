frase = input("Ingrese una frase: ")
palabras = frase.split()

vistas = set()
resultado = []
for palabra in palabras:
    if palabra not in vistas:
        vistas.add(palabra)
        resultado.append(palabra)
print(" ".join(resultado))