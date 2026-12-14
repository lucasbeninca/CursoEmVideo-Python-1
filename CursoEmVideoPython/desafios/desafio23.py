
num = input("Digite um numero de 0 a 9999: ")

fatiada = frase = num[0:4]
unidade = fatiada[3]
dezena = fatiada[2]
centena = fatiada[1]
milhar = fatiada[0]

print(' \n  Unidade: {}, \n  Dezena: {}, \n Centena: {}, \n Milhar: {}'.format(unidade,dezena,centena,milhar))


#solucão matemática
# numeroEscolhido = int(input("Digite o numero de 0 a 9999: "))
# unidade = numeroEscolhido % 10
# dezena = numeroEscolhido // 10 % 10
# centena = numeroEscolhido // 100 % 10
# milhar = numeroEscolhido // 1000 % 10

# print("Unidade: ", unidade)
# print("Dezena: ", dezena)
# print("Centena: ", centena)
# print("milhar: ", milhar)
