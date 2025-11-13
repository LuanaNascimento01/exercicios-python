maisdemil = 0
total = 0
cont = 0
maisbarato = 0
barato =''

while True:
    produto = str(input('Nome do produto: '))
    valor = float(input('Valor do produto: R$'))
    cont += 1
    total += valor
    if valor > 1000:
        maisdemil += 1
    if cont == 1:
        maisbarato = valor
        barato = produto
    else:
        if valor < maisbarato:
            maisbarato = valor
            barato = produto

    continua = ' '
    while continua not in 'SN':
        continua = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    if continua == 'N':
        break
print(f'O total da compra foi R${total:.2f}')
print(f'{maisdemil} produtos custam mais de mil reais')
print(f'O produto mais barato é {barato} que custa R${maisbarato:.2f}')


