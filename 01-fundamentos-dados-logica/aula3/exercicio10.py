# Calcule o IMC conforme tabela e fórmula abaixo:

# Tabela de IMC (Adultos — OMS)


# IMC (kg/m²)	Classificação
# Abaixo de 18,5	Baixo peso
# 18,5 a 24,9	Peso normal
# 25,0 a 29,9	Sobrepeso
# 30,0 a 34,9	Obesidade grau I
# 35,0 a 39,9	Obesidade grau II
# 40,0 ou mais	Obesidade grau III

print("-" * 25)
altura = float(input("Digite sua altura: "))
peso = float(input("Digite seu peso: "))
print("-" * 25)
print(f'\nCom {altura} de altura e {peso} kgs. \n')
imc = peso / (altura ** 2)

match imc:
    case value if value < 18.5:
        print("Baixo peso")
    case value if value < 25:
        print("Peso normal")
    case value if value < 30:
        print("Sobrepeso")
    case value if value < 35:
        print("Obesidade grau I")
    case value if value < 40:
        print("Obesidade grau II")
    case _:
        print("Obesidade grau III")