#Faça um programa que leia a largura e altura de uma parede em metros, calcule sua área e a
#quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta, pinta uma área de 2m²

altura = float(input('Digite a altura em metros: '))
largura = float(input('Digite a largura em metros: '))
area = altura * largura
tinta = area / 2

print('A área da parede é de {}m², portanto a quantidade de tinta necessária para pintá-la é de {} litros.'.format(area, tinta))