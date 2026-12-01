#Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
#Exemplo:
#Entrada: 10 * 2
#Saída esperada: 10 * 2 = 20

n1 = float(input("Digite um número: "))
n2 = float(input("Digite outro numero: "))

print('--' * 35)
print(f'\nOpções de Cálculo:\n\n1 - Soma\t2 - Subtração\t3 - Multiplicação\t4 - Divisão\n')
operacao_matematica = int(input(f'\nDigite a operação desejada: '))
print('--' * 35)
print(f'RESULTADO: \n')
match operacao_matematica:
    case 1:
        soma = n1 + n2
        print(f'{n1} + {n2} = {soma:.0f}')
    case 2:
        subtracao = n1 - n2
        print(f'{n1} - {n2} = {subtracao:.0f}')
    case 3:
        multiplicacao = n1 * n2
        print(f'{n1} x {n2} = {multiplicacao:.1f}')
    case 4:
        if n2 != 0:
            divisao = n1 / n2
            print(f'{n1} / {n2} = {divisao:.1f}')
        else:
            print("Não é possivel fazer divisão por zero.")
    case _:
        print(f'Operação Inválida, fechando programa.')
print(f'\n')


