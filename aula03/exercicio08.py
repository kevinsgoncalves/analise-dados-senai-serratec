#  Um motorista deseja colocar no seu tanque X reais de gasolina. Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento, eexibir quantos litros ele conseguiu colocar no tanque.

p_gasolina = float(input("Digite o valor do Litro da Gasolina: "))
v_pagamento = float(input("Digite o valor do Pagamento: "))

if v_pagamento > 0 and p_gasolina > 0:
    tanque = v_pagamento / p_gasolina
    print(f'No tanque há: {tanque:.1f} litros de gasolina.')
else: 
    print("Valores inválidos!")