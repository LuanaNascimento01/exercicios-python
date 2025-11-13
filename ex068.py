from random import randint

vit = 0

while True:
    jogador = int(input('Digite um número: '))
    computador = randint(0, 11)
    total = jogador + computador
    escolha = ' '
    while escolha not in 'PI':
        escolha = str(input('Você escolhe par ou ímpar? [P/I]? ')).upper().strip()[0]
    print(f'Você digitou {jogador} e o computador {computador}')
    print('DEU PAR' if total % 2 == 0 else 'DEU ÍMPAR')
    if escolha == 'P':
        if total % 2 == 0:
            print('Você GANHOU!')
            print('Vamos jogar novamente?')
            vit = vit + 1
        else:
            print('Você perdeu!')
            break
    elif escolha == 'I':
        if total % 2 == 1:
            print('Você GANHOU!')
            print('Vamos jogar novamente?')
            vit = vit + 1
        else:
            print('Você perdeu!')
            break
print(f'GAME OVER! Você venceu {vit} vezes.')


