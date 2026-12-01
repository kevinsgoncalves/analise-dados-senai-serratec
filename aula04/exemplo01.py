nome = input("Nome do Cliente: ")
saldo = float(input("Digite o Saldo do Cliente: "))
saque = float(input("Digite o Valor do Saque: "))

if saque <= 0:
    print("Valor do Saque inválido!")
elif saque > saldo:
    print("Valor Insuficiente para realizar Saque!")
else:
    saldo -= saque
    print(f'Saque realizado com sucesso.\tSeu saldo atual é R${saldo:.2f}')
    