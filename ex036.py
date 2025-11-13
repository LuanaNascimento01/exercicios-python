vi = float(input('Qual o valor do imóvel? R$'))
sal = float(input('Qual sua renda individual mensal? R$'))
anos = int(input('Em quantos anos pretende pagar o imóvel? '))
pm = vi / (anos * 12)
# mínimo = sal *30 /100
print('Para pagar uma casa de {:.2f} em {} anos, a prestação será de {:.2f}'.format(vi,anos,pm))
if pm <= sal * 30 / 100:
    print('Empréstimo aprovado!'.format(pm))
else:
    print('Empréstimo negado. \nSua renda não é compatível com o valor do imóvel.')

