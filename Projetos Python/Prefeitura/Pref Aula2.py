


'''
notas = []
bimestre = ['primeiro', 'segundo', 'terceiro', 'quarto']
resultado = ['']
soma = 0

for i in range(4):
    notas.append(float(input(f'informe a nota do {bimestre[i]} bimestre: ')))
    soma = soma + notas[i]
media = soma/4
print(f'A sua média foi {(media):.2f}.')

if (media <0 or media >10):    
    print('algo errado não está certo!')
elif (media >=7 and media <=10):
    print('passou!')
elif (media >=4 and media <7):
    print('final!')
else: 
    print('reprovado')


nota1 = float(input('informe a primeira nota: '))
nota2 = float(input('informe a segunda nota: '))
nota3 = float(input('informe a terceira nota: '))
nota4 = float(input('informe a quarta nota: '))

media = (nota1+nota2+nota3+nota4)/4

print(f'{media:.2f}')

if(media>10):
    print('algo errado não está certo!!!')
elif(media >= 7):
    print('Passsou de ano!')
elif(media >=4 ):
    print('Vai para recuperação!')
else:
    print('Reprovado!')

    '''