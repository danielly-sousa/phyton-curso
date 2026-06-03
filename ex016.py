#Crie um programa que leia um número real qualquer pelo teclado e mostra na tela sua porção inteira
import math
num = float(input('Digite um número real: '))
print('A porção inteira é {}'.format(math.trunc(num)))

#codigo sem necessidade da biblioteca
#num = float(input('Digite um número real: '))
#print('A porção inteira é {}'.format(int(num)))