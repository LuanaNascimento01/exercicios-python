somaidade = 0
maioridadehomem = 0
nomevelho = ''
mulherjovem = 0

for p in range(1, 5):
    print('------ {}° PESSOA ------'.format(p))
    nome = str(input('Digite o nome: ')).strip()
    idade = int(input('Digite a idade: '))
    sexo = str(input('Digite o sexo [M/F]: ')).strip()

    somaidade += idade

    if p == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maioridadehomem:
        maioridadehomem = idade
        nomevelho = nome

    if sexo in 'Ff' and idade < 20:
        mulherjovem += 1

médiaidade = somaidade / 4

print('------ ANALISANDO DADOS ------')
print('A média de idade do grupo é {:.1f}'.format(médiaidade))
print('O homem mais velho tem {} anos e se chama {}'.format(maioridadehomem , nomevelho))
print('{} mulher(e)s tem menos de 20 anos'.format(mulherjovem))






