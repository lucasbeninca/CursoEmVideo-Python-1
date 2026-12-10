altura = float(input('Digite a altura da parede: '))
largura = float(input('Digite a largura da parede: '))
area = altura * largura
LitrosTinta = area / 2
print('altura é: {}, a largura é {}, e a área é : {} m², e será preciso {:.4f} Litros de tinta para pintar'.format(altura, largura, area, LitrosTinta))