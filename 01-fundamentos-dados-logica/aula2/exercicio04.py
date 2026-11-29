# Criar um algoritmo que leia dois números inteiros e imprima a seguinte saída: 
# Dividendo, Divisor, Quociente e Resto

dividendo = int(input("Digite o valor a ser dividido: "))
divisor = int(input("Por quanto ele será dividido? "))

quociente = dividendo / divisor
resto = dividendo % divisor

print (f'{dividendo} // {divisor} = {quociente:.2f} e vai sobrar {resto}.')

