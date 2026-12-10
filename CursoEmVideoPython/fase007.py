# Operadores arritméticos
# 5 + 2 == 7 soma
# 5 - 2 == 3 subtracao
# 5 * 2 == 10 multiplicacao
# 5 / 2 == 2.5 divisao
# 5 ** 2 == 25 potencia
# 5 // 2 == 2 divisao inteira
# 5 % 2 == 1 resto da divisao

# Ordem de precedência
# 1 - ()
# 2 - **
# 3 - * / // %
# 4 - + -

##########################################

n1 = int(input('Um valor: '))
n2 = int(input('Outro valor: '))
soma = n1 + n2
multipicacao = n1 * n2
divisao = n1 / n2
divisaoInteira = n1 // n2
exponenciacao = n1 ** n2
restoDivisao = 5%2
print('A soma é: {}, o produto é: {}, a divisao é: {:.4f} \n , Divisao inteira é: {}, exponenciacao é: {:.4f},' \
' O Resto da Divisao é: {}'.format(soma,multipicacao,divisao,divisaoInteira,exponenciacao,restoDivisao))
