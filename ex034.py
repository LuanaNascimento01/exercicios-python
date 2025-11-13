sal = float(input('Qual é o salário do funcionário? R$'))
if sal >= 1250:
    aumento = sal+(sal*10/100)
    print('Considerando que o funcionário ganha R${:.2f}, com o aumento de 10% seu salário será R${:.2f}'.format(sal, aumento))
else:
    aumento = sal+(sal*15/100)
    print('Considerando que o funcionário ganha R${:.2f}, com o aumento de 15% seu salário será R${:.2f}'.format(sal, aumento))

