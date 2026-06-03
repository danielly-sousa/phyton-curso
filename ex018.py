#Faça um programa que leia um ângulo qualquer e mostre na tela o valor de
#seno, cosseno e tangente desse ângulo

import math
angulo = float(input('Digite o valor do ângulo: '))
sen = math.sin(math.radians(angulo)) #radians está convertendo para radiano
cos = math.cos(math.radians(angulo))
tg = math.tan(math.radians(angulo))

print('O seno do ângulo {:.2f} é {:.2f}, o cosseno é {:.2f} e a tangente é {:.2f}'.format(angulo, sen, cos, tg))