# PRIMEIRA SOLUCAO

# cidade = input("Digite o nome da Cidade: ")
# cidadeM = cidade.upper()
# divide = cidadeM.split()
# ComecaComSanto = 'SANTO' in divide[0]
# print(ComecaComSanto) 

cidade = input('Digite o nome da Cidade: ').strip()
print('SANTO' in cidade[:5].upper())