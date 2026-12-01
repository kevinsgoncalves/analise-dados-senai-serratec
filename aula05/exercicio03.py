# Fazer um algoritmo para que seja lida uma determinada quantidade de números. O usuário deverá ser perguntado se deseja continuar (S/s) caso outro caracter for digitado o programa será finalizado somando o total dos números digitados e exibindo a média.

soma = 0.0
contador = 0

while True:
    numero = float(input("Digite um número: "))
    soma += numero
    contador += 1

    continuar = input("Deseja continuar? (S/s): ").strip().lower()
    if continuar != "s":
        break

media = soma / contador if contador > 0 else 0
print(f"\nQuantidade de números digitados: {contador}")
print(f"Soma total: {soma}")
print(f"Média: {media:.2f}")