#Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um
#triangulo retangulo, calcule e mostre o comprimento da hipotenusa
import math
cato = float(input('Digite o cateto oposto: '))
cata = float(input('Digite o cateto adjacente: '))
hipotenusa = math.hypot(cato,cata)

print('A hipotenusa vale {:.2f}'.format(hipotenusa))