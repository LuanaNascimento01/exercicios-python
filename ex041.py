from datetime import date
nasc = int(input('Qual o ano de nascimento do atleta? '))
atual = date.today().year
idade = atual - nasc
print('Considerando que o atleta nasceu em {}, em {} ele(a) tem {} anos'.format(nasc, atual, idade))

if idade < 10:
    print('Classificação: MIRIM')
elif idade >= 10 and idade < 15:
    print('Classificação: INFANTIL')
elif idade >=15 and idade < 20:
    print('Classificação: JÚNIOR')
elif idade >= 20 and idade < 26:
    print('Classificação: SÊNIOR')
else:
    print('Classificação: MASTER')

