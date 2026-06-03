#Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento
#Para salários superiores a R$1.250, calcule um aumento de 10%
#Para inferiores ou iguais, o aumento será de 15%

sal = int (input ('Qual o seu salario?'))

if sal > 1250:
    nsal = sal + (sal * 10/100)
    print ('Seu novo salário com aumento de 10% é {}'.format(nsal))
elif sal <= 1250:
    nsal = sal + (sal * 15/100)
    print('Seu novo salário com aumento de 15% é {}'.format(nsal))