# Criar um algoritmo que receba quatro notas e calcule a média. Se a média for maior que 7 deverá ser exibida a mensagem aprovado
# caso contrário deverá ser exibida a mensagem reprovado.

n1 = float(input("Digite a nota 01: "))
n2 = float(input("Digite a nota 02: "))
n3 = float(input("Digite a nota 03: "))
n4 = float(input("Digite a nota 04: "))

media = (n1 + n2 + n3 + n4) / 4

if media > 7:
    print (f'Aprovado com uma média {media:.1f}')
else:
    print (f'Reprovado com uma média {media:.1f}') 
