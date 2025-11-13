print('Bem-vindo ao radar!')
km = float(input('Quantos kilômetros por hora você está? '))
if km<=80:
    print('Ok! Você está dentro do permitido!')
else:
    print('Você excedeu o limite permitido.')
    m = (km-80)*7
    print('Você deverá pagar uma multa de R${:.2f}'.format(m))
print('Tenha um ótimo dia! Dirija com segurança!')
