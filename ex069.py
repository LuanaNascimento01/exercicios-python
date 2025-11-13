mulhermenos20 = 0
homem = 0
mais18 = 0

while True:
    print('-'*30)
    print('CADASTRE UMA PESSOA')
    print('-'*30)
    idade = int(input('Digite a idade: '))
    if idade >= 18:
        mais18 += 1
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Digite o sexo: [M/F] ')).upper().strip()[0]
        if sexo == 'F' and idade < 20:
            mulhermenos20 += 1
        if sexo == 'M':
            homem += 1
    continua = ' '
    while continua not in 'SN':
        continua = str(input('Quer continuar cadastrando? [S/N] ')).upper().strip()[0]
    if continua == 'N':
        break

print('-'*30)
print('ACABOU')
print(f'{mais18} tem mais de 18 anos')
print(f'{homem} homens foram cadastrados')
print(f'{mulhermenos20} mulheres com menos de 20 anos foram cadastradas')
