#Escreva um programa que encontre o valor máximo entre 2 números
#Exemplo:
#Entrada:

#Digite um número: 2
#Digite outro número: 1

#Saída:

#O número 2 é maior que o número 1

n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro numero: "))

if n1 > n2:
    print (f'{n1} é maior que {n2}.')
else:
    print (f'{n2} é maior que {n1}')