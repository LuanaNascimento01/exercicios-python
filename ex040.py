nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda note: '))
media = (nota1 + nota2) / 2
print('Considerando sua nota {:.1f} e {:.1f}, a média do alunos é de {:.1f}'.format(nota1, nota2, media))
if media < 5.0:
    print('O aluno está REPROVADO')
elif media > 5.0 and media < 7.0 :
    print('O aluno está de RECUPERAÇÃO')
elif media >= 7.0:
    print('O aluno está APROVADO')

