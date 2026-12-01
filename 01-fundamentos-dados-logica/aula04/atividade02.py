idade = 20
possui_habilitacao = True

if idade >= 18 and possui_habilitacao:
    print("Pode dirigir!")
else:
    print("Não pode dirigir!")
    
# TERNÁRIO DO EXEMPLO ACIMA

print("Pode Dirigir" if idade >= 18 and possui_habilitacao else "Pode dirigir!")