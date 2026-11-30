#Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
#Exemplo:
#Entrada: 10 * 2
#Saída esperada: 10 * 2 = 20

n1 = int(input("Digite um número: "))
n2 = int(input("Digite outro numero: "))

print('--' * 35)
print(f'\nOpções de Cálculo:\n\n1 - Soma\t2 - Subtração\t3 - Multiplicação\t4 - Divisão\n')
operacao_matematica = int(input(f'\nDigite a operação desejada: '))
print('--' * 35)
print(f'RESULTADO: \n')
match operacao_matematica:
    case 1:
        soma = n1 + n2
        print(f'{n1} + {n2} = {soma}')
    case 2:
        subtracao = n1 - n2
        print(f'{n1} - {n2} = {subtracao}')
    case 3:
        multiplicacao = n1 * n2
        print(f'{n1} x {n2} = {multiplicacao}')
    case 4:
        divisao = n1 / n2
        print(f'{n1} / {n2} = {divisao:.1f}')
    case _:
        print(f'Operação Inválida, fechando programa.')
print(f'\n')


