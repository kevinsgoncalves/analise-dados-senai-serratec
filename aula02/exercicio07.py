#  Sistema de folha de pagamento
# Uma empresa deseja calcular o salário de seus funcionários.
# Solicite:
# • Nome do funcionário.
# • Salário-base.
# • Quantidade de horas extras.
# • Valor da hora extra.
# Calcule:
# • Total de horas extras.
# • Salário bruto.
# • Desconto de 8% referente ao INSS (valor didático simplificado).
# • Vale Transporte 6%
# • Salário líquido.
# Apresente todos os valores formatados com duas casas decimais

nome_funcionario = input("Digite o nome do funcionário: ")
salario_base = float(input("Qual é o salário base atual? "))
q_hora_extra = int(input("Quantas horas extras foram feitas? "))
v_hora_extra = float(input("Qual é o valor da hora extra? "))

##########

total_h_extra = q_hora_extra * v_hora_extra
salario_bruto = salario_base + total_h_extra
inss = salario_bruto * 0.08
vale_transporte = salario_bruto * 0.06
salario_liquido = salario_bruto - inss - vale_transporte

##########

print(
    f"\nCONTRA-CHEQUE\n\nNome Funcionário: {nome_funcionario}\n\nSalário Base: R$ {salario_base:.2f}\nTotal em hora extra: R$ {total_h_extra:.2f}\n\nSalário Bruto: R$ {salario_bruto:.2f}\n\nDESCONTOS\n\nINSS: R$ {inss:.2f}\nVale Transporte: R$ {vale_transporte:.2f}\n\nSalário Liquido: R$ {salario_liquido:.2f}\n"
)
