#Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milimetros

medida = float(input('Digite a medida em metros: '))
#acrescentando o calculo de km, hm, dam e dm
km = medida / 1000
hm = medida / 100
dam = medida / 10
dm = medida * 10
cent = medida * 100
mili = medida * 1000
print('A medida de {}m, corresponde a:' .format(medida))
print ('{}km \n{}hm \n{}dam \n{}dm \n{}cm \n{}mm' .format(km, hm, dam, dm, cent, mili))