print('{:-^40}'.format(' LOJAS DA LU '))
vp = float(input('Insira o valor da sua compra: R$'))
print('Escolha a forma de pagamento: ')
fp = int(input('Digite [1] para pagamento à vista dinheiro/cheque \nDigite [2] para pagamento à vista no cartão \nDigite [3] para pagar em até 2x no cartão \nDigite [4] para pagar em 3x ou mais no cartão: \n'))
if fp == 1:
    vf = vp - (vp * 10 / 100)
    print('Com pagamento à vista em dinheiro/cheque, o valor da compra terá um desconto de 10%. \nEntão o que custava R${:.2f} passa a custar R${:.2f}'.format(vp, vf))
elif fp == 2:
    vf = vp - (vp * 5 / 100)
    print('Com pagamento à vista no cartão, o valor da compra terá um desconto de 5%. \nEntão o que custava R${:.2f} passa a custar R${:.2f}'.format(vp, vf))
elif fp == 3:
    parcela = vp /2
    print('Sua compra será parcelada em 2x de R${:.2f} SEM JUROS. \nA compra continua custando R${:.2f}'.format(parcela, vp))
elif fp == 4:
    vf = vp + (vp * 20 / 100)
    totalparc = int(input('Em quantas vezes deseja parcelar? '))
    parcela = vp / totalparc
    print('Sua compra será parcelada em {}x de R${:.2f} COM JUROS DE 20%. \nA compra que custava R${:.2f} passa a custar R${:.2f}'.format(totalparc, parcela, vp, vf))
else:
    print('Opção inválida. Tente novamente!')
