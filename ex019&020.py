#Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que o ajude
#lendo o nome deles e escrevendo o nome do escolhido.

from random import choice, shuffle

aluno1 = (input('Digite o nome do primeiro aluno: '))
aluno2 = (input('Digite o nome do segundo aluno: '))
aluno3 = (input('Digite o nome do terceiro aluno: '))
aluno4 = (input('Digite o nome do quarto aluno: '))
lista = [aluno1,aluno2,aluno3,aluno4]

print ('O aluno escolhido é: ', choice(lista),'\n')

#O mesmo professor quer sortear a ordem de apresentação de trabalho dos alunos.
#Faça um programa que leia o nome dos quatro alunos e a ordem sorteada.

shuffle(lista)
print('A ordem de apresentação é: ')
print (lista)