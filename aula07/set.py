# ORDENAÇÃO DE LISTAS

numeros = [10,4,9,10,5,4,30,20]
nums = list(set(numeros)) #-> ordena a lista sem elementos repetidos.
print(nums)

cores = ["Verde","Azul","Amarelo","Preto","Branco"]
cores2 = ["Rosa","Marrom","Cinza","Laranja"]
cores3 = cores

print(id(cores)) #-> atribuição de endereço unico a uma vareável.

print(id(cores2))
print(id(cores3))


#cores.sort()
#print(cores)
#print(sorted(cores))
#print (cores)