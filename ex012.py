#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto
#O novo desafio pediu descontos diferentes para valores a vista e a prazo

preco= float(input('Digite o preço inicial:'))
descontov = preco-(preco*10/100)
descontop = preco-(descontov*8/100)

print('O valor do produto com desconto a vista é {:.2f} e com desconto a prazo é {}.'.format(descontov, descontop))