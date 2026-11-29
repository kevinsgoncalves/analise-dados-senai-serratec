# Escreva um programa que leia a temperatura em Celsius e retorne o valor em Fahrenheit
# F = C x 1,8 + 32
# Para que você consiga converter de grau Celsius para Fahrenheit, basta multiplicar a 
# temperatura em graus Celsius por 1,8 e somar 32.
# Exemplo:
# 37º C para Fahrenheit:
# F = 37 x 1,8 + 32;
# F = 98,6;
# 37 graus Celsius equivalem a 98,6 graus Fahrenheit.


def celsius_fahrenheit(n):
    f = n * 1.8 + 32
    return f

def fahrenheit_celsius(n):
    c = (n - 32) / 1.8
    return c

celcius = int(input("Digite a temperatura em graus celcius: "))
print(
    f"Convertendo {celcius}° Celcius, temos: {celsius_fahrenheit(celcius):.1f}° Fahrenheit!"
)

# CASTING Fahrenheit para Celsius
fahrenheit = float(input("Digite a temperatura em graus fahrenheit: "))
print(
    f"Convertendo {fahrenheit:.1f}° Fahrenheit, temos: {fahrenheit_celsius(fahrenheit):.0f}° Celcius!"
)

print()