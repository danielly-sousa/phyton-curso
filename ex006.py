#Faça um programa que leia um número inteiro e mostre na tela seu antecessor e sucessor

num = int(input('Digite um número: '))
suc = num + 1
ant = num - 1
dobro = num * 2
triplo = num * 3
raiz = num ** (1/2)

print ('O antecessor de {} é {} e o sucessor é {}' .format(num, ant, suc))

#Crie um algoritmo que leia um número e mostre o seu dobro, seu triplo e sua raiz quadrada

print ('O dobro de {} é {}, o triplo é {} e a raiz quadrada é {:.2f}'.format(num, dobro, triplo, raiz))