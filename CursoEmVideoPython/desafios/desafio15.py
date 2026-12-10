dias = int(input('Dias alugados o carro: '))
km = int(input('Quantos KM rodados: '))
pago = (dias * 60) + (km * 0.15)
print('valor a ser pago é de {} R$'.format(pago))

