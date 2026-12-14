frase = input('Digite uma frase: ')
print('A Frase é: {}'.format(frase))

asNaFrase = frase.count('a')
print('Nesta frase temos  {}, vezes a letra a'.format(asNaFrase))

primeiroA = frase.find('a')
print('O primerio A vem na posicão: {},'.format(primeiroA))

ultimoA = frase.rfind('a')
print('O Ultimo A vem na posicão: {},'.format(ultimoA))