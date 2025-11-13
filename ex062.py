print('GERADOR DE PA')
print('='*30)

pt = int(input('Informe o primeiro termo: '))
r = int(input('Informe a razão: '))

termo = pt
cont = 1
total = 0
mais = 10

while mais != 0:
    total += mais
    while cont <= total:
        print('{} ->'.format(termo), end=" ")
        termo += r
        cont += 1
    print('PAUSA')

    mais = int(input('Quantos termos você quer mostrar a mais? '))
print('='*30)
print('Progressão finalizada com {} termos mostrados'.format(total))
