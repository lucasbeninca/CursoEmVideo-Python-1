# PRIMEIRO FEITO
# import math
# angulo = float(input("Digite um angulo qualquer: "))
# AnguloEmRadianos = math.radians(angulo)
# seno = math.sin(AnguloEmRadianos)
# cosseno = math.cos(AnguloEmRadianos)
# tangente = math.tan(AnguloEmRadianos)
# print("O respectivo Seno: {}, \n Cosseno: {} e \n Tangente: {}, \n do angulo {}".format(seno,cosseno,tangente,angulo))

import math
angulo = float(input('Digite um ângulo: '))
seno = math.sin(math.radians(angulo))
coseno = math.cos(math.radians(angulo))
tangente = math.tan(math.radians(angulo))
print('O seno: {:.2f}, Consenho: {:.2f} e a Tangente {:.2f} do ângulo {:.2f} graus'.format(seno,coseno,tangente,angulo))
