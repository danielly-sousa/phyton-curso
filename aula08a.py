import math
#para importar uma funcionalidade especifica, utilizar a formatação from math import
#importando o método diretamente, não é necessario incluir o math.
num = int(input('Digite um número: '))
raiz = math.sqrt(num)
print ('A raiz de {} é igual a {:.2f}'.format(num, math.ceil(raiz)))

#a função ceil arredonda o numero para cima e a função floor arredonda o número para baixo.

#import random - para números aleatórios
#num = random.random() / random.randint (1,10)
#exemplo acima onde random () importa números aleatorios entre 0 e 1 e randint está importando
#números aleatórios entre 1 e 10.
#print (num) mostra o número na tela