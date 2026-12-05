try:
    numero = int(input('Digite um número:'))
    print(60/numero) #Caso digite 0 o codigo é abortado caindo em except
    print("Continuação de programa...")
except:
    print('Não é possível dividir número por zero!')
print("Fim de programa!")
