n = 0

n = int(input('Digite um número [999 para parar]: '))

cont = 0
soma = 0

while n != 999:
    cont += 1
    soma += n
    n = int(input('Digite outro valor [999 para parar]: '))

print('Você digitou {} número(s) e a soma entre eles é {}'.format(cont, soma))
