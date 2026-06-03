#Faça um programa que leia uma frase pelo teclado e mostre:
    #Quantas vezes aparece a letra "A"
    #Em que posição ela aparece a primeira vez
    #Em que posição ela aparece a última vez

#frase = input('Digite uma frase: ')

#print (frase.lower().count('A',0))
#print (frase.count('A',0, 20))

#==========SOLUÇÃO DA CORREÇÃO=====================
frase = str (input('Digite uma frase: ')).upper () .strip ()

print ('A letra "A" aparece {} vezes na frase'.format(frase.count('A')))
print ('A primeira letra "A" apareceu na posição {}'.format(frase.find('A')+1))
print ('A última letra "A" apareceu na posição {}'.format(frase.rfind('A')+1)) #rfind para procurar a partir do lado direito