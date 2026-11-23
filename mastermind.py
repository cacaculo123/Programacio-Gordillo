respuesta = []
colores = ["v", "b", "g", "e", "t", "l"]
intentos = 10
import random

cSecret = random.sample(colores, 4)
print(cSecret)

respuesta = input("Intenta adivinar el código secreto, introduce 4 colores separados por comas\n").split(",")

while respuesta != cSecret:
    for i in range(len(respuesta)):
        usados = []
        if respuesta[i] == cSecret[i]:
            respuesta[i] = "R"
            usados.append(respuesta[i])
        elif respuesta[i] in cSecret and respuesta[i] not in usados:
            respuesta[i] = "O"
            usados.append(respuesta[i])
        elif respuesta[i] not in cSecret or respuesta[1] in usados:
            respuesta[i] = "X"

    print(respuesta)
    intentos -= 1

    if intentos > 0:
        respuesta = input("Vuelve a intentar adivinar el código secreto, introduce 4 colores separados por comas\n").split(",")

    if intentos == 0:
        print("Se acabaron los intentos, el código secreto era: ", cSecret)
        break
if respuesta == cSecret:
    print("¡Felicidades! Has adivinado el código secreto.")

