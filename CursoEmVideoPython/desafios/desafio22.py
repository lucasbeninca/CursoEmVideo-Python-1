############# minha resolucão

nomePessoa = str(input('Digite seu Nome: ')).strip()

nomeMaiusculo = nomePessoa.upper()
print('Seu nome e MAIÚSCULO: {}'.format(nomeMaiusculo))

nomeMinusculo = nomePessoa.lower()
print('Seu nome em minúsculas: {},'.format(nomeMinusculo))

fraseFormatada = len(nomePessoa.replace(' ',''))
print('Seu nome tem ao todo {} letras'.format(fraseFormatada))

separaFrase = nomePessoa.split()
primeiroNome = separaFrase[0]
print('seu primeiro nome tem {} letras'.format(len(primeiroNome)))




# ######################### sem salvar em variváveis
nomePessoa = str(input('Digite seu nome: ')).strip()
print('Seu nome e MAIÚSCULAS: {},'.format(nomePessoa.upper()))
print('Seu nome e minúsculas: {},'.format(nomePessoa.lower()))
print('Seu nome tem ao todo {} letras'.format(len(nomePessoa)-nomePessoa.count(' ')))
print('Seu primeiro nome tem {} letras'.format(nomePessoa.find(' ')))