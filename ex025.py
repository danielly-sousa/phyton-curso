# Crie um programa que leia o nome de uma pessoa e diga se ela tem "SILVA" no nome.

#nome = input('Digite seu nome: ')
#ver = nome.find("Silva")

#print (ver)

#==========SOLUÇÃO DA CORREÇÃO=====================
nome = str (input('Digite seu nome: ')) .strip ()
print ('Seu nome tem Silva? {}' .format ('SILVA' in nome.upper()))