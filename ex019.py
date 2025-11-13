import random

a1 = (input('Digite o nome do primeiro aluno: '))
a2 = (input('Digite o nome de outro aluno: '))
a3 = (input('Digite o nome de outro aluno: '))
a4 = (input('Digite o nome de mais um aluno: '))

lista = [a1,a2,a3,a4]

sorteio = random.choice(lista)

print('O aluno escolhido é {}'.format(sorteio))

