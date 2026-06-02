#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário. com 15% de aumento.

sal = float(input('Digite o salário atual do funcionário:'))
aum = float (sal + (sal*15/100))

print('O novo salário com aumento de 15% é: {:.2f}'.format(aum))