# ENTRADA DE DADOS E CASTING (CONVERSOR DE TIPOS)

nome = input("Digite o seu nome: ")
idade = int(input("Digite sua idade: "))
print(nome, idade)
print(type(nome), type(idade))

# EXERCICIOS

# Criar uma exercicio para que vc Entre com um nº e exiba seu sucessor e antecessor

numero = int(input("Digite um numero: "))
print(f"{numero - 1} <- {numero} -> {numero + 1}")

# Entre com um valor e converta para centímetros e milímetros

# Uma empresa paga R$10.00 por hora normal trabalhada e R$ 15.00 por hora extra. Escreva um algoritmo que leia o total de horas normais trabalhadas e o total de horas extras trabalhadas por um empregado em um ano e calcule o salário anual deste trabalhador.
# Exemplo : Entrada :
#          Digite o número de horas trabalhadas no ano : 1760
# 	       Digite o número de horas extras trabalhadas no ano : 400
#          Saída :    Seu salário anual é de : R$ 23600

hora_normal = float(input("Digite o número de horas trabalhadas no ano: "))
hora_extra = float(input("Digite o número de horas extras trabalhadas no ano: "))

total_anual = (hora_normal * 10.00) + (hora_extra * 15.00)

print(
    f"Com {hora_normal:.0f} horas normais a R$10,00 e {hora_extra:.0f} horas extras a R$15,00, temos um total anual de R${total_anual:.2f}."
)
