frutas = ["morango", "tangerina", "abacaxi", "uva"]

#FOR TRADICIONAL USANDO LEN
for i in range(len(frutas)):
    print(i, frutas[i])

#FOR USANDO ENUMERATE

for indice, frutas in enumerate(frutas):
    print(indice, frutas)