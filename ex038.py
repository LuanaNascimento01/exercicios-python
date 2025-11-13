num1 = int(input('Digite um número inteiro: '))
num2 = int(input('Digite outro número inteiro: '))
print('--='*20)
print('COMPARANDO OS VALORES...')
print('--='*20)
if num1 > num2:
    print('O primeiro valor é MAIOR.')
elif num1 < num2:
    print('O segundo valor é MAIOR.')
else:
    print('Não existe valor maior, os dois números são iguais.')
