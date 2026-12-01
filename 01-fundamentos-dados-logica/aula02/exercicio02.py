# Entre com alguns dados de uma pessoa nome, email, peso e altura e imprima os dados em uma única linha.

#DADOS PESSOAIS

nome = input("Digite um nome: ")
email =  input("Digite um email: ")
peso = int(input("Digite o peso: "))
altura = float(input("Digite a altura: "))

print (f'Seu nome é %s, seu email é: %s. Você têm %d kgs e %.2f de altura.' %(nome, email, peso,altura)) 