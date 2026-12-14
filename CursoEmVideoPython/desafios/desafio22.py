nomePessoa = input("Digite seu Nome: ")
nomeMaiusculo = nomePessoa.upper()
print(nomeMaiusculo)

nomeMinusculo = nomePessoa.lower()
print(nomeMinusculo)

fraseFormatada = len(nomePessoa.replace(' ',''))
print(fraseFormatada)

SeparaFrase = nomePessoa.split()
primeiroNome = SeparaFrase[0]
print(len(primeiroNome))