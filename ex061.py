pt = int(input('Digite o primeiro termo de uma PA: '))
r = int(input('Digite a razão de uma PA: '))
termo = pt
c = 1

while c <= 10:
    print('{} ->'.format(termo), end=" ")
    termo = termo + r
    c += 1
print('FIM')
