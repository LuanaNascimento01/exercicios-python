n = 0
s = 0
cont = 0
while True:
    n = int(input('Digite um valor: '))
    if n == 999:
        break
    s = s + n
    cont = cont +1
print(f'Você digitou {cont} valores')
print(f'E a soma dos valores digitados é {s}')



