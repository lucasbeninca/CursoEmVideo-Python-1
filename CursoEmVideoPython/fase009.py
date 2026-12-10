frase = 'Curso em Vídeo Python'

#FATIAMENTO
fraseFormatada = frase[9:13]
print(fraseFormatada)

# Do 9 ao 21 pulando de 2 em 2
fraseFormatada = frase[9:21:2]
print(fraseFormatada)

# Comeca no 9 e vai até o final pulando de 2 em 2 
fraseFormatada = frase[9::2]
print(fraseFormatada)

#Conta quantos espacos tem na frase
len(frase)

#Conta quantas vezes determinado caractere aparece na frase
frase.count('o')

#Conta quantos caracteres tem dentro do range
frase.count('o',0,13)

#Busca a String informada ele mostra a posicão que comecou o deo
frase.find('deo')

#Outra forma de buscar um valor e receber um true ou false
'Curso' in frase

#https://youtu.be/a7DH88vk2Sk?list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6&t=1172