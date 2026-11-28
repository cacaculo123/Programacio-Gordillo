respuesta = []
usados = []
colores = ["v", "b", "g", "e", "t", "l"]
intentos = 10
import random

cSecret = random.sample(colores, 4)
print(cSecret)

print("INSTRUCCIONES\n" "- El codigo debe estar puesto de esta manera: 1,1,1,1\n" "- Las respuestas deben ser las siguientes letras, las cuales hacen referencia a los diferentes colores:\n" "v = rojo,   b = azul\n" "g = amarillo   e = verde\n" "t = naranja   l = lila\n" "- 10 intentos para descubrir el codigo, si no lo consigues, el juego terminara\n")
respuesta = input("Intenta adivinar el código secreto\n").split(",")

while respuesta != cSecret:
    for i in range(len(respuesta)):
        if respuesta[i] == cSecret[i]:
            usados.append(respuesta[i])
            respuesta[i] = "R"
        elif respuesta[i] in cSecret and respuesta[i] not in usados:
            usados.append(respuesta[i])
            respuesta[i] = "O"
        else:
            respuesta[i] = "X"


    print(respuesta)
    intentos -= 1

    if intentos > 0:
        respuesta = input(f"te quedan {intentos} intentos, vuelve a poner tu respuesta\n").split(",")

    if intentos == 0:
        print("Se acabaron los intentos, el código secreto era: ", cSecret)
        break #Pongo el break para que salga de la while loop
if respuesta == cSecret:
    print("¡Felicidades! Has adivinado el código secreto.")

