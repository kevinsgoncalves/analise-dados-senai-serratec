# A padaria Hotpão vende uma certa quantidade de pães franceses e uma quantidade
# de broas a cada dia.
# Cada pãozinho custa R$ 0,50 e a broa custaR$ 5,00. Ao final do dia, o dono
# quer saber quanto arrecadou com a venda dos pães e broas (juntos), e quanto
# deve guardar numa conta de poupança(10% do total arrecadado).
# Você foi contratado para fazer os cálculos para o dono.
# Com base nestes fatos, faça um algoritmo para ler as quantidades de
# pães e de broas, e depois calcular os dados solicitados.

v_paozinho = 0.50
v_broa = 5.00

q_paozinho = int(input("Quantos pães foram vendidos? "))
q_broa = int(input("Quantas broas foram vendidas? "))

paozinho = v_paozinho * q_paozinho
broa = v_broa * q_broa
lucro_bruto = paozinho + broa
poupanca = lucro_bruto * 0.10
lucro_liquido = lucro_bruto - poupanca

print("-" * 20)
print(f"TABELA DE PREÇOS\n\nPãozinho: R${v_paozinho:.2f}\tBroa: R${v_broa:.2f}")
print("-" * 20)
print(
    f"\nRELATÓRIO\n\nVenda de Pães: R${paozinho:.2f}\tVenda de Broas: R${broa:.2f}\n\nLucro Bruto: R${lucro_bruto:.2f}\nPoupança: R${poupanca:.2f}\nLucro Liquido: R${lucro_liquido:.2f}\n"
)
