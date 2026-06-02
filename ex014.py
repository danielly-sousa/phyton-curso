#Escreva um programa que converta uma temperatura digitada em C° e converta para F°.

celsius = float(input('Digite a temperatura em C°: '))
fahren = (celsius * 9/5)+32
print('A temperatura de {}C° corresponde a {}F°'.format(celsius,fahren))