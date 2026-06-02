num1 = input ('Digite um número: ')
num2 = input ('Digite mais um número: ')
#int também pode ser adicionado antes do input. ex: int(input())
soma = int (num1) + int (num2)
#print ('A soma entre', num1,'e' ,num2, 'é: {}'.format(soma)) / é um formato antigo do phyton
print ('A soma entre {} e {} vale {}'.format (num1,num2,soma))