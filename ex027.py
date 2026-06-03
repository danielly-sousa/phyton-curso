#Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último
    #nome separadamente.

#nome = input ('Digite seu nome: ')
#div = nome.split()
#print (div [:0])
#print (div [0]) #exibindo primeiro nome

#==========SOLUÇÃO DA CORREÇÃO=====================
nome = str (input ('Digite seu nome: ')) .strip()
n = nome.split() #MEU RACIOCINIO TAVA CERTO QUE ODIO
print ('Prazer em te conhecer!')
print ('Seu primeiro nome é {}' .format(n[0]))
print ('Seu último nome é {}' .format(n[len(n)-1])) #len (n) para saber quantas posições e -1 porque conta o 0