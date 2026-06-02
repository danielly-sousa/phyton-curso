#Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que o ajude
#lendo o nome deles e escrevendo o nome do escolhido.

from random import choice, random, shuffle

aluno1 = (input('Digite o nome do primeiro aluno: '))
aluno2 = (input('Digite o nome do segundo aluno: '))
aluno3 = (input('Digite o nome do terceiro aluno: '))
aluno4 = (input('Digite o nome do quarto aluno: '))

print ('O aluno escolhido é: ', choice([aluno1, aluno2, aluno3, aluno4]))

#O mesmo professor quer sortear a ordem de apresentação de trabalho dos alunos.
#Faça um programa que leia o nome dos quatro alunos e a ordem sorteada.

deck = (aluno1 + aluno2 + aluno3 + aluno4).split()
shuffle(deck)
print('A ordem de apresentação é: ', deck)