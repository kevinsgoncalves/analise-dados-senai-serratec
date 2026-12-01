# Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for.

texto = input("Digite uma palavra ou frase: ")
limpo = "".join(char.lower() for char in texto if not char.isspace())

invertido = ""
for i in range(len(limpo) - 1, -1, -1):
    invertido += limpo[i]

if limpo and limpo == invertido:
    print(f'"{texto}" É um palíndromo.')
else:
    print(f'"{texto}" NÃO é um palíndromo.')