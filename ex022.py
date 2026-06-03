#Crie um programa que leia o nome completo de uma pessoa e mostre:
    #o nome com todas as letras maiusculas
    #o nome com todas as letras minusculas
    #quantas letras ao todo - sem considerar espaços
    #quantas letras tem o primeiro nome

nome = input('Digite seu nome completo: ')
print(nome.upper()) #todas as letras maiúsculas
print(nome.lower()) #todas as letras minúsculas
#==========SOLUÇÃO DA CORREÇÃO=====================
#print ('Seu nome tem o total {} letras' . format (len (nome) - nome.count (' '))) // solução da correção para
                                                                                       #contar as letras do nome
#print ('Seu primeiro nome tem {} letras'.format (nome.find (' '))) // onde for encontrado o primeiro espaço
                                                                    #será a quantidade de caracteres do primeiro nome
#==========MINHA SOLUÇÃO=====================
nome2 = nome.split() #dividindo o nome em matriz
print (nome2) #exibindo o nome em matriz
print(len (nome2 [0] + nome2[1] + nome2[2] + nome2[3])) #somando as quantidades de letras em cada casa da matriz,
                                                            #retornando assim a quantidade de letras excluindo espaços
print (len(nome2[0])) #quantidade de letras do primeiro nome