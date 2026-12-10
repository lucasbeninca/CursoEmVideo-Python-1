
valor = input('Digite algo: ')
print('\n O tipo primitivo deste valor é: ', type(valor), 
      '\n Só tem Espacos?:  ', valor.isspace(),
      '\n É um numero  ', valor.isnumeric(),
      '\n É alafabético?  ', valor.isalpha(),
      '\n É alfanumérico?  ', valor.isalnum(),
      '\n Está em maiúsculas?  ', valor.isupper(),
      '\n Está em minúsculas?  ', valor.islower(),
      '\n Está captalizada?  ', valor.istitle()
      )