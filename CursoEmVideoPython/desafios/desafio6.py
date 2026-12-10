###########################################################################################################
# OPCÃO - 1

# numero = int(input(' Digite um número: '))
# dobro = numero * 2
# triplo = numero * 3
# raizQuadrada = numero ** (1/2)
# print(' Número: {}, \n O seu dobro: {}, \n O seu Triplo: {}, \n a Raiz: {:.4f}'.format(numero,dobro,triplo,raizQuadrada))

###########################################################################################################
# OPCÃO - 2 

numero = int(input(' Digite um número: '))
print(' Número: {}, \n O seu dobro: {}, \n O seu Triplo: {},' \
' \n a Raiz: {:.4f}'.format(numero, (numero *2), (numero * 3), pow(numero,(1/2))))
