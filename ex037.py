num = int(input('Digite um número inteiro: '))
print('Vamos converter esse número para outras bases?\n Digite [1] para converter para base BINÁRIA\n Digite [2] para converter para base OCTAL\n Digite [3] para converter para base HEXADECIMAL:\n')
escolha = int(input('Sua escolha: '))
if escolha == 1:
    print('O número {} convertido para binário é {}'.format(num,bin(num)[2:]))
elif escolha == 2:
    print('O número {} convertido para octal é {}'.format(num, oct(num)[2:]))
elif escolha == 3:
    print('O número {} convertido para hexadecimal é {}'.format(num, hex(num)[2:]))
else:
    print('Opção inválida. Tente novamente.')


