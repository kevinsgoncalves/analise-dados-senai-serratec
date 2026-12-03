frutas = ['morango', "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja")#<- insere elemento no final da lista
frutas.insert(2, "banana")#<- insere o elemento numa posição dentro da lista
frutas.append(input("Digite uma fruta: "))#<- invoca um pedido de item e add ele no final da lista
frutas.remove("uva")#<-remove o ultimo item
frutas.pop()#<- remove o ultimo da lista
del frutas[0] #<- apaga da lista a partir do index selecionado.
print(frutas)