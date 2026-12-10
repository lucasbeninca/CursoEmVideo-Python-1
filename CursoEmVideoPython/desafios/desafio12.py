preco = float(input('Digite o preco do produto R$: '))
novoPreco = preco - (preco * 5 / 100)
print('preco antigo: {}, menos 5% de desconto é igual ao novo preco: {}.'.format(preco, novoPreco))