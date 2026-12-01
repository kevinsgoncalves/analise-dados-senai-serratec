# Peça uma palavra ao usuário e conte quantas vogais ela possui.

palavra = input("Digite uma palavra: ").strip()
vogais = "aeiouáéíóúâêîôûãõ"
total_vogais = 0

for letra in palavra.lower():
    if letra in vogais:
        total_vogais += 1

print(f'A palavra "{palavra}" possui {total_vogais} vogal(is).')