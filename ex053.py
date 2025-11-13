frase = str(input('Digite uma frase para verificar se é um palíndromo: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''

for letra in range(len(junto)-1, -1, -1):
    inverso = inverso + junto[letra]
print(inverso)

if junto == inverso:
    print('É um palíndromo')
else:
    print('Não é um políndromo')