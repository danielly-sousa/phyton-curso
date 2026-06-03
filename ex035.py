#Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não
#formar um triângulo

r1 = int(input('Digite o primeiro valor: '))
r2 = int(input('Digite o segundo valor: '))
r3 = int(input('Digite o terceiro valor: '))
if r1 > r2 > r3:
    print('É possível formar um triângulo')
    if r1 < r3 and r2 < r3:
        print('É possível formar um triângulo')
        if r1 < r3 and r2 < r3:
            print('Não é possível formar um triângulo')