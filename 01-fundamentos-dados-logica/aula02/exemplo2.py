#Aula 02 -  Introdução a Python

#VAREÁVEIS
name = "Kevin"
age = 32
email = "kevin@gmail.com"
money = 25000
active = True

#CALCULAR MÉDIA
nota1 = 8
nota2 = 4
media = (nota1 + nota2) / 2

# PRINT NÃO FORMATADO
print(name, age, email,money,active, media)

#FORMATAÇÃO F-STRING
print(
    f"Nome: {name}\nIdade: {age}\nEmail: {email}\nSalário: {money}\nNota Total: {media}"
)

# ATRIBUIÇÃO MULTIPLA
altura, bairro, cidade, uf = 1.65, "Centro", "Petrópolis", "RJ"
print(f"Altura: {altura}\nBairro: {bairro}\nCidade: {cidade}\nUF: {uf}\n")

#DESCOBRINDO O TIPO NA VAREAVEL

print(type(name), type(altura), type(active))


