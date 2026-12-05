# CRIAÇÃO DE MATRIZ

matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# INSERINDO DADOS NA MATRIZ
matriz.append([10, 11, 13])

#print(matriz[0][1])

#IMPRIME TUDO
for linha in matriz:
    print(linha)

# IMPRIME TODOS OS ELEMENTOS DA MATRIZ
for linha in matriz:
    for elemento in linha:
        print(elemento)
