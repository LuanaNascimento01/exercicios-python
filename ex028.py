import random
from time import sleep
print('--=--'*20)
print('Estou pensando em um número de 1 a 10. Consegue adivinhar?')
print('--=--'*20)
na = random.randint(1,10)
n= int(input('Digite o número que você acha que estou pensando: '))
print('PROCESSANDO...')
sleep(3)
if na==n:
    print('Parabéns! Você conseguiu me vencer!')
else:
    print('GANHEI! Eu pensei no número {} e você achava que era o número {}.'.format(na,n))
