# LISTAS

paises = ["Brasil", "USA", "China", "Chile", "Bolívia"]
pais = input('Insira o país que será removido da lista: ')

for pais in paises:
    if pais.lower == paises.lower:
        paises.remove(pais)
        print(f"O país {pais}, foi removido!")
        break
    else:
        print("Pais não encontrado")
print(paises)