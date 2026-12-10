salario = float(input('Digite o salario do funcionário R$: '))
novoSalario = salario + (salario * 15 / 100)
print('O Salario anterior: {}, mais o aumento de 15% é: {.2f}.'.format(salario, novoSalario))