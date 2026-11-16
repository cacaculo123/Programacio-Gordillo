'''
nPar = []
for i in range(17, 100):
    if i % 2 == 0:
        nPar.append(i)

print(nPar)
'''

'''
nA = 0
palabra = input("Pon una palabra\n")
for i in range(len(palabra)):
    if palabra[i] == "a":
        nA += 1

print(palabra,"tiene", nA, "letras 'a'")
'''

'''
n10 = 0
index = []
notas = [[6,6,7,10,9],[10,7,6,7,7],[5,5,10,7,10]]
for i in range(len(notas)):
    for j in range(len(notas[i])):
        if notas[i][j] == 10:
            n10 += 1
            print("En la fila", i, "y columna", j, "hay un 10")

print("Hay", n10, "notas de 10, las cuales estan situadas en las siguientes posiciones:" , index)   
'''

