#Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados
    #exibindo unidade, centena, dezena e milhar.

#num = input('Digite um número: ')
#dividir = num.strip()
#print ('Unidade: ',dividir[3])
#print ('Dezena: ', dividir[2])
#print ('Centena: ',dividir[1])
#print ('Milhar: ', dividir[0])

#==========SOLUÇÃO DA CORREÇÃO=====================
#SOLUÇÃO 1 - ASSIM COMO A MINHA, FUNCIONA APENAS COM OS 4 DIGITOS INFORMADOS
#num = int (input('Digite um número: '))
#n = str (num)
#print ('Analisando o número {}'.format (num))
#print ('Unidade: {}' .format (n[3]))
#print ('Dezena: {}' .format (n[2]))
#print ('Centena: {}' .format (n[1]))
#print ('Milhar: {}' .format (n[0]))

#SOLUÇÃO 2 - SOLUÇÃO MATEMATICA
num = int (input('Digite um número: '))
u = num // 1 % 10 #será feita a divisão inteira por 1 e depois sera retirado o resto da divisão por 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print ('Analisando o número {}'.format (num))
print ('Unidade: {}' .format (u))
print ('Dezena: {}' .format (d))
print ('Centena: {}' .format (c))
print ('Milhar: {}' .format (m))