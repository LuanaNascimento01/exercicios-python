from math import sqrt
co = float(input('Digite o cumprimento do cateto oposto: '))
ca = float(input('Digite o cumprimento do cateto adjacente: '))
hipo = (co**2) + (ca**2)
print('O cateto oposto sendo {} e o cateto adjacente sendo {}, o valor da hipotenusa do triângulo é {:.2f}'.format(co,ca,sqrt(hipo)))
