n = int(input('Digite um número inteiro: '))
t = 0
for c in range(1, n+1):
    if n % c == 0:
        print('\033[31m', end=' ')
        t = t+1
    else:
        print('\033[34m', end=' ')
    print('{}'.format(c), end=' ')
print('\nO número {} foi divisível {} vezes'.format(n, t))
if t == 2:
    print('E por isso, ele É PRIMO')
else:
    print('E por isso, ele NÃO É PRIMO')