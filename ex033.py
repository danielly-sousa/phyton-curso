#Faça um programa que leia 3 números e mostre qual é o maior e qual o menor.

n1 = int(input('Digite o primeiro numero: '))
n2 = int(input('Digite o segundo numero: '))
n3 = int(input('Digite o terceiro numero: '))

if n1 > n2 and n1 > n3:
    print ('O {} é o maior'.format(n1))
    if n1 < n2 and n1 < n3:
        print('O {} é o menor'.format(n1))
        if n2 < n1 and n2 < n3:
            print('O {} é o maior'.format(n2))
            if n3 < n2:
                print ('O {} é o menor'.format(n3))
                if n3 < n1:
                    print ('O {} é o menor'.format(n3))