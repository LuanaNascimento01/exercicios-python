frase = str(input('Digite uma frase: ')).upper().strip()
print('Quantas vezes a letra A aparece na frase? {}'.format(frase.count('A')))
print('Em que posição ela aparece pela primeira vez? {}'.format(frase.find('A')+1))
print('Em que posição ela aparece pela última vez? {}'.format(frase.rfind('A')+1))