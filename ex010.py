#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostra quantos dólares ela pode comprar

real = float(input('Digite quanto você tem em real: '))
#dolar = float(real * 0.20)
#cálculo pós correção / valor mais exato
dolar = real / 5.27
print('Você pode comprar ${:.2f} dólares (nosso dinheiro nao vale nada, F)'.format(dolar))