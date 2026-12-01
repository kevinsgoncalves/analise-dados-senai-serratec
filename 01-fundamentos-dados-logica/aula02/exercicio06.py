# Criar um algoritmo para ler um tempo em segundos e fazer a impressão no 
# console no seguinte formato: hora:minuto:segundos

tempo_segundos = int(input("Digite o tempo em segundos: "))


hora = tempo_segundos // 3600
resto_hora = tempo_segundos % 3600
minuto = resto_hora // 60
resto_minuto = minuto % 60
segundos = resto_minuto

print(f'{hora}:{minuto}:{segundos}')