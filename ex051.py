pt = int(input('Digite o primeiro termo de uma progressão aritimética: '))
r = int(input('Digite a razão da progressão aritimética: '))
d = pt + 10 * r
for c in range(pt, d, r):
    print(c)
