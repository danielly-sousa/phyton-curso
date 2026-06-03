frase = 'Curso em Vídeo Phyton'
print(frase [1:15:2]) #escolhendo o inicio, fim e quantos caracteres pulados na frase
print(frase.count('o'))
print(frase.upper().count('O'))
print (len(frase)) #lendo tamanho
print (len(frase.strip())) #strip remove espaços indesejados antes e depois
print (frase.replace('Phyton', 'Android'))
print ('Curso' in frase)) #verifica se ha a palavra na frase/retorno boleano
print (frase.find('Curso')) #indica em que posição se inicia a palavra na frase
print (frase.split()) #separa as palavras da frase em uma lista


#para colocar na tela textos grandes, utilizar 3 aspas duplas
#phyton é case sensitive
#é possivel atribuir a lista a uma variável e pedir uma posição especifica / ex: atribuir a lista
    #a variavel dividido e entao realizar o comando print (dividido [0]) e ele irá retornar a primeira palavra
        #adicionando mais um numero entre colchetes é possivel selecionar a letra na posição daquela palavra
            #ex: print (dividido [2][3]) ele irá retornar a letra da posição 3 da palavra 2 da lista
