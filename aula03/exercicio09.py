#  Faça um algoritmo que leia um número e 
#  retorne como resposta se ele é par ou impar

n = int(input("Digite um número: "))

# if n % 2 == 0:
#     print(f'O número {n} é Par!')
# else:
#     print(f'O número {n} é Impar!')

print("É Par" if n % 2 == 0 else "É Ímpar")