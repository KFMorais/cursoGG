nome = 'klewerton'
candidato = 'kbeton'

i = 0
j = 0

while True:
    if nome[i] == candidato[j]:
        i += 1
        j += 1
    else:
        i += 1
    if len(nome) == i:
        break
if len(candidato) == j:
    print('S')
else:
    print('N')