from datetime import date

atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc
print('Quem nasceu em {} tem {} anos em {}'.format(nasc, idade, atual))
if idade == 18:
    print('Você precisa se alistar imediatamente!')
elif idade < 18:
    saldo = idade - 18
    ano = atual - saldo
    print('Ainda faltam {} anos para seu alistamento'.format(saldo))
    print('Você deverá se alistar em {}'.format(ano))
elif idade > 18:
    saldo = idade - 18
    ano = atual - saldo
    print('Você deveria ter se alistado há {} ano(s)'.format(saldo))
    print('O ano do seu alistamento foi em {}'.format(ano))



