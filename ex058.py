import random

acertou = False
tentativas = 0
na = random.randint(0,10)

print('Estou pensando em um número entre 0 e 10. Consegue adivinhar?')

while not acertou:
    nj = int(input('Digite sua jogada: '))
    tentativas += 1
    if nj == na:
        acertou = True
    else:
        if nj < na:
            print('Tente um número maior.')
        elif nj > na:
            print('Tente um número menor.')

print('Acertou! Você precisou de {} tentativas até acertar'.format(tentativas))
