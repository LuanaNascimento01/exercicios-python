km = float(input('Qual a distância em Km/h você percorrerá em sua viagem? '))
if km <= 200:
    v = km * 0.50
    print('Considerando {}km/h, o valor da passagem é R${:.2f}'.format(km, v))
else:
    print('Considerando {}km/h valor da passagem é R${:.2f}'.format(km, km*0.45))
