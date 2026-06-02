#Faça um programa que leia um número inteiro qualquer e mostre na tela sua tabuada.

#num = int(input('Digite um número: '))
#x1 = num*1
#x2 = num*2
#x3 = num*3
#x4 = num*4
#x5 = num*5
#x6 = num*6
#x7 = num*7
#x8 = num*8
#x9 = num*9
#x10 = num*10
#print('Segue tabuada de {}' .format(num))
#print('{}x1 = {}' .format(num, x1))
#print('{}x2 = {}' .format(num, x2))
#print('{}x3 = {}' .format(num, x3))
#print('{}x4 = {}' .format(num, x4))
#print('{}x5 = {}' .format(num, x5))
#print('{}x6 = {}' .format(num, x6))
#print('{}x7 = {}' .format(num, x7))
#print('{}x8 = {}' .format(num, x8))
#print('{}x9 = {}' .format(num, x9))
#print('{}x10 = {}' .format(num, x10))

#solução pós correção / jeito mais rápido e simples
#variáveis não são necessárias pois a tabuada é apenas para exibição e não armazenamento de valores

num = int(input('Digite um número para exibir a sua tabuada: '))
print('=' * 12)
print ('TABUADA DO {}'.format(num))
print ('{} x {:2} = {}'.format(num ,1, num * 1))
print ('{} x {:2} = {}'.format(num ,2, num * 2))
print ('{} x {:2} = {}'.format(num ,3, num * 3))
print ('{} x {:2} = {}'.format(num ,4, num * 4))
print ('{} x {:2} = {}'.format(num ,5, num * 5))
print ('{} x {:2} = {}'.format(num ,6, num * 6))
print ('{} x {:2} = {}'.format(num ,7, num * 7))
print ('{} x {:2} = {}'.format(num ,8, num * 8))
print ('{} x {:2} = {}'.format(num ,9, num * 9))
print ('{} x {:2} = {}'.format(num ,10, num * 10))
print('=' * 12)