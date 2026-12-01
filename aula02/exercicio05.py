# Fazer um algoritmo para ler a distância percorrida em km e o total gasto de
# combustível, no final deverá ser exibido o consumo médio do carro.


# Exemplos práticos por km

# • Carro econômico (15 km/l): cerca de 0,067 L/km (1 litro a cada 15 km).
# • Carro médio (10 km/l): 0,10 L/km (1 litro a cada 10 km).
# • Carro menos econômico (8 km/l): 0,125 L/km (1 litro a cada 8 km).
# • Moto média (30 km/l): cerca de 0,033 L/km (1 litro a cada 30 km).

km_percorrido = float(input("Digite distância percorrida: "))
gasto_combustivel = float(input("Quanto foi gasto em combustivel? "))
consumo_medio = km_percorrido / gasto_combustivel

print(
    f"Percorrendo {km_percorrido:.0f} km e gastando R$ {gasto_combustivel:.2f} em combustivel, teremos um consumo médio de: R$ {consumo_medio:.2f} por km rodado."
)
