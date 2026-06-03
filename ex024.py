#Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO"

#cidade = input('Digite o nome da cidade: ')
#ver = cidade.find('SANTO')

#print (ver)

#==========SOLUÇÃO DA CORREÇÃO=====================
cidade = str (input('Digite o nome da cidade: ')).strip() #strip para eliminar os espaços em excesso digitados
print(cidade [:5].upper() == 'SANTO')