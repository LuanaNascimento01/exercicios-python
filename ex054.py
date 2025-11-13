from datetime import date
atual = date.today().year

totalmaior = 0
totalmenor = 0

for c in range(1, 8):
    nasc = int(input('Digite o ano de nascimento da {}° pessoa: '.format(c)))
    idade = atual - nasc
    if idade >= 18:
        totalmaior += 1
    else:
        totalmenor+=1

print('{} pessoas são maiores de idade'.format(totalmaior))
print('{} pessoas são menores de idade'.format(totalmenor))
