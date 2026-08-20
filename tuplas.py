lista =["rojo", "azul", "rojo", "verde"]
no_repetidos = list(set(lista))
no_repetidos.sort(key=lista.index)
tupla = tuple(no_repetidos)
print(tupla)