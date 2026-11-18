respuesta = []
colores = ["v", "b", "g", "e", "t", "l"]
intentos = 10
import random

cSecret = random.sample(colores, 4)
print(cSecret)

respuesta = input("Intenta adivinar el código secreto, introduce 4 colores separados por comas\n").split(",")

while intentos > 0 and respuesta != cSecret:
    for i in range(len(respuesta)):
        pos = i
        if respuesta[i] == cSecret[i]:
            print("El color", respuesta[i], "está en la posición correcta")
            print(respuesta[pos], i)
    break