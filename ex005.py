#ordem de precedencia operações aritmeticas:
#1 - parêntese - nao existirão colchetes e chaves nas expressoes aritmeticas em phyton
#2 - ** potências/exponeciação
#3 - *(multiplicação) /(divisao) //(divisão inteira) %(resto da divisão)
    # - caso estejam na mesma expressão, será resolvido o que vier primeiro
#4 - + e -
#OBS: é possivel calcular a raiz quadrada elevando a potencia 1/2

n1 = int (input('Digite um valor: '))
n2 = int (input('Digite outro valor: '))
s= n1+n2
m= n1*n2
d= n1/n2
di= n1//n2
e= n1**n2
print ('A soma vale {}, o produto é {} e a divisão é {:.3f}'.format(s,m,d))
    #:.3f siginifica 3 casas decimais em número float
    #após o format é possivel acrescentar o end='' que evitará a quebra de linha entre o texto dos dois prints.
    #\n quebra a linha do texto
print ('A divisão inteira é {} e a potência é {}'.format(di,e))
#print ('A soma vale {}'.format(s))
#print ('O produto vale {}'.format(m))
#print ('O resultado vale {}'.format(d))
#print ('A divisão inteira vale {}'.format(di))
#print ('A potência é {}'.format(e))