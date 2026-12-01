# Faça um programa para que leia a idade e o nome de um jogador de futebol.
# Categorias:
# De 10-17: categorias de base
# 18-40: profissional
# acima de 40: master
# abaixo de 10: escolinha
# A resposta deverá ser conforme exemplo abaixo:
# Entrada:
# nome: João
# idade: 30
# Categoria: Profissional

# ORIGINALMENTE ESCRITO

# nome_jogador = input("Digite o nome do jogador: ")
# idade_jogador = int(input("Digite a idade do Jogador: "))

# if idade_jogador < 10:
#     print(f'{nome_jogador}. \nCategoria: Escolinha.')
# elif idade_jogador >= 10 and idade_jogador <= 17:
#     print(f'{nome_jogador}. \nCategoria: Base.')
# elif idade_jogador >= 18 and idade_jogador <= 40:
#     print(f'{nome_jogador}. \nCategoria: Profissional.')
# else:
#     print(f'{nome_jogador}. \nCategoria: Master.')

# REFATORADO

nome_jogador = input("Digite o nome do jogador: ").strip()
idade_jogador = int(input("Digite a idade do jogador: "))

if idade_jogador < 0:
    print("Idade inválida.")
elif idade_jogador < 10:
    categoria = "Escolinha"
elif 10 <= idade_jogador <= 17:
    categoria = "Base"
elif 18 <= idade_jogador <= 40:
    categoria = "Profissional"
else:
    categoria = "Master"

if idade_jogador >= 0:
    print(f"nome: {nome_jogador}\nCategoria: {categoria}")