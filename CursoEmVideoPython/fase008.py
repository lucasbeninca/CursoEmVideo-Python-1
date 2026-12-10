#TRABALHANDO COM MODULOS #import
# import math
# num = int(input('Digite um número: '))
# raiz = math.sqrt(num)
# print('A Raiz de {}, é {}'.format(num, math.ceil(raiz)))

#TAMBEM PODEMOS IMPORTAR APENAS ALGUMAS FUNCÕES DE math
from math import sqrt,ceil
num = int(input('Digite um número: '))
raiz = sqrt(num)
print('A Raiz de {}, é {}'.format(num, ceil(raiz)))