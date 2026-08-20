agenda = {}

while  True:
    nombre = input("Nombre: ")
    if nombre == "fin":
        break
    telefono = input("telefono: ")
    agenda [nombre] = telefono
print(agenda)    