#Escreva um programa que leia a velocidade de um carro.
#Se ele ultrapassar 80km/h mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar R$7,00 por cada km acima do limite.

vel = int(input('Qual a velocidade do carro? '))
m = (vel - 80) *7
if vel > 80:
    print('Você foi multado no valor de {}!' .format(m))
print('Tenha um bom dia!')