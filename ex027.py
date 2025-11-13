nome = str(input('Insira seu nome completo: ')).strip()
n = nome.split()
print('Seu primeiro nome é: {}'.format(n[0]))
u = (n[len(n)-1])
print('Seu último nome é {}'.format(u))

