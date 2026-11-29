# Calcule a média de três notas

n1 = float(input("Digite nota 01: "))
n2 = float(input("Digite nota 02: "))
n3 = float(input("Digite nota 03: "))
media = (n1 + n2 + n3) / 3

print(
    f"Com as notas: {n1:.1f}, {n2:.1f} e {n3:.1f} temos uma média de {media:.1f} no total."
)
