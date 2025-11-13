a = float(input('Informe a primeira medida: '))
b = float(input('Informe a segunda medida: '))
c = float(input('Informe a terceira medida: '))

'''tria = a < b + c and b < a + c and c < a + b
if tria and a == b and b == c:
    print('As medidas informadas FORMAM UM TRIÂNGULO.')
    print('E correspodem as medidas de um triângulo EQUILÁTERO.')
elif tria and a == b != c or b == c != a or c == a != b:
    print('As medidas informadas FORMAM UM TRIÂNGULO.')
    print('E correspodem as medidas de um triângulo ISÓSCELES.')
elif tria and a != b != c:
    print('As medidas informadas FORMAM UM TRIÂNGULO.')
    print('E correspondem as medidas de um triângulo ESCALENO.')
else:
    print('As medidas informadas NÃO FORMAM UM TRIÂNGULO.')'''

# Outra solução é colocar if dentro de if e deixar o código menor, ex:

if a < b + c and b < a + c and c < a + b:
    print('As medidas informadas FORMAM UM TRIÂNGULO ')
    if a == b == c:
        print('EQUILÁTERO')
    elif a != b != c != a:
        print('ESCALENO')
    else:
        print('ISÓSCELES')
else:
    print('As medidas informadas NÃO FORMAM UM TRIÂNGULO.')


