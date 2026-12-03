# Revisão dos exercicios da Aula 05

# PALINDROMO

texto = input("Digite a Palavra: ")
texto_invertido = ""

for letra in texto:
    texto_invertido = letra + texto_invertido

if texto == texto_invertido:
    print("É um palíndromo!")
else:
    print("Não é palíndromo!")
