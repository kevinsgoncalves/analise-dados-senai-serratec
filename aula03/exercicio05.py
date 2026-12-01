# Implemente um programa que considera as seguintes opções para determinar se o usuário usará a fila preferencial ou a fila comum.
# O usuário usa a fila preferencial caso :
# ● Possui mais de 65 anos : Usa fila preferencial
# ● É deficiente físico : Usa fila preferencial
# ● É gestante : Usa fila preferencial
# O programa recebe como entrada nome, a idade, e a condição especial do usuário, se houver.
# Exemplo de entrada: Maria, 22, deficiente
# Saída esperada: Fila preferencial


nome = input(f'Digite seu nome: ')
idade = int(input(f'Digite sua idade: '))
print(f"\nResponda com S ou N\n")
deficiente_fisico = input("Possui alguma imobilidade: ")
gestante = input("É gestante: ")

if (idade > 65) or (deficiente_fisico == "S" or deficiente_fisico == "s") or (gestante == "S" or gestante == "s"):
    print(f'{nome}, {idade} anos, Fila Preferêncial.')
else: 
    print(f'{nome}, {idade} anos, Fila Normal.')