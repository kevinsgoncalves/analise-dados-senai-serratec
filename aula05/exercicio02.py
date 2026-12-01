#Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo usuário e diga no final quantos são de maior e menor idade.

quantidade = int(input("Quantas pessoas serão avaliadas? "))

maiores = 0
menores = 0

for i in range(1, quantidade + 1):
    idade = int(input(f"Digite a idade da {i}ª pessoa: "))
    if idade >= 18:
        maiores += 1
    else:
        menores += 1

print(f"\nTotal de maiores de idade (18+): {maiores}")
print(f"Total de menores de idade: {menores}")