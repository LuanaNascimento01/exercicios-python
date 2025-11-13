print('-'*20)
print('ANÁLISE DE NÚMEROS')
print('-'*20)

resp = 'S'

soma = 0
quant = 0
média = 0
maior = 0
menor = 0

while resp in 'Ss':
    n = int(input('Digite um valor: '))
    soma = soma + n
    quant = quant + 1
    if quant == 1:
        maior = n
        menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n

    resp = str(input('Quer continuar? [S/N] ')).upper().strip()[0]

média = soma / quant

print('-'*30)
print('Você digitou {} números e a soma deles foi {}'.format(quant, soma))
print('A média dos números que você digitou foi de {:.1f}'.format(média))
print('O maior número digitado foi {} e o menor número digitado foi {}'.format(maior, menor))