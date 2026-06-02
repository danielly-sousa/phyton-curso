#Escreva um programa que pergunta a quantidade de km percorridos por um carro alugado e a quantidade de
#dias do aluguel. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R0,15 por km rodado.

dias = int(input('Quantos dias com o carro? '))
km = float(input('Quantos km rodados? '))
alugel = float ((dias *60) + (km*0.15))

print('O valor do aluguel por {} dias e {} km rodados é de R${:.2f}'.format(dias,km,alugel))