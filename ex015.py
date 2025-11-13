km = float(input('Quantos Km foram percorridos? '))
d = int(input('Por quantos dias o carro ficou alugado? '))
pp = (km*0.15) + (d*60)
print('O preço a pagar considerando {}km por {} dias, é R${:.2f}'.format(km, d, pp))
