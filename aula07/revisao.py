# IMPORTAÇÕES DE FUNÇÕES

import random

numero_secreto = random.randint(1,100)
tentativas = 0

print("Tentativa de acerto do número")

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"Acertou o numero {numero_secreto} em {tentativas}")
        break
    elif palpite < numero_secreto:
        print("Dica: O número deve ser maior!")
    else:
        print("Dica: O número deve ser menor!")

# obs: Correlacionei com o notação big-O

