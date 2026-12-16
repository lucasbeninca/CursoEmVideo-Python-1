frase = 'Curso em Vídeo Python'

#FATIAMENTO COMECA NO 9 E VAI ATÉ O 12
fraseFormatada = frase[9:12]
print(fraseFormatada)

# Do 9 ao 21 pulando de 2 em 2
fraseFormatada = frase[9:21:2]
print(fraseFormatada)

# Comeca no 9 e vai até o final pulando de 2 em 2 
fraseFormatada = frase[9::2]
print(fraseFormatada)

#Conta quantos caracteres tem a frase inclusive os espacos.
len(frase)

#Conta quantas vezes determinado caractere aparece na frase
frase.count('o')

#Conta quantos caracteres o tem dentro do range
frase.count('o',0,13)

#Busca a String informada ele mostra a posicão que comecou o deo
frase.find('deo')

#Outra forma de buscar um valor e receber um true ou false
'Curso' in frase

#Usando a funcionalidade replace encontra Python e substitue por Android
frase.replace('Python','Android')

#deixando em MAIUSCULA e minuscula
frase.upper()
frase.lower()

#capitalizando - joga todos os caracteres para minusculo e só o primeiro fica em maiusculo
frase.capitalize()

#parecido com o captaliza analisa a string pelos espacos ve quantas palavras tem e capitaliza.
frase.title()

#remov os espacos ao inicio e ao final variacões rstrip() e lstrip()
frase.strip()

#divisão da string
frase.split()

#usando o join para juntar 
'-'.join(frase)

