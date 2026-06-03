#Desenvolva um programa que pergunte a distância de uma viagem em km.
#Calcule o preço da passagem, cobrando R$0,50 por km para viagens de até 200km
#e R$0,45 para viagens mais longas

dist = int (input('Qual a distância de sua viagem (em km)? '))
if dist <= 200:
    dist = dist * 0.50
    print('O valor da sua viagem é: R$ {:.2f}'.format(dist))
else:
    dist = dist * 0.45
    print('O valor da sua viagem é: R$ {:.2f}'.format(dist))