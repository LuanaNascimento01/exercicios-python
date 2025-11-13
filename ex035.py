print('-='*15)
print('ANALISADOR DE TRIÂNGULOS')
print('-='*15)
a = float(input('Primeira medida: '))
b = float(input('Segunda medida: '))
c = float(input('Terceira medida: '))
if a < b + c and b < a + c and c < a + b:
    print('\033[1;35mCom essas medidas você consegue formar um triângulo!\033[m')
else:
    print('Essas medidas não são suficientes para formar um triângulo.')
