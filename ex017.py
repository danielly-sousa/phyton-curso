#Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um
#triangulo retangulo, calcule e mostre o comprimento da hipotenusa
import math
cato = float(input('Digite o cateto oposto: '))
cata = float(input('Digite o cateto adjacente: '))
hipotenusa = math.hypot(cato,cata)

print('A hipotenusa mede {:.2f}'.format(hipotenusa))

#calculo da hipotenusa na matematica
#hipotenusa = (cato**2 + cata**2)**(1/2)
#print ('A hipotenusa vai medir {}' .format(hipotenusa))