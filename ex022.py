nome = str(input('Digite seu nome completo: ')).strip()
mai = nome.upper()
print('Analisando seu nome...\nSeu nome escrito em maiúsculo é: {}'.format(mai))
min = nome.lower()
print('Seu nome escrito em maiúsculo é: {}'.format(min))
nome2 = len(nome)-nome.count(' ')
print('Seu nome tem {} letras'.format(nome2))
primeiro = nome.find(' ')
print('Seu primeiro nome tem {} letras'.format(primeiro))




