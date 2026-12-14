cidade = input("Digite o nome da Cidade: ")
cidadeM = cidade.upper()
divide = cidadeM.split()
ComecaComSanto = 'SANTO' in divide[0]

print(divide)
print(ComecaComSanto) 