notas = []
posicao = []
x = int(input('Informe a quantidade de notas a serem lançadas (de 1 a 5): '))
soma = 0
media = 0
if (0 < x <= 5):

    for i in range (x):
        notas.append(float(input('informe as notas do aluno: ')))
        posicao.append(i+1)

    for i in range (x):
        print(f'Nota {posicao[i]}: {notas[i]}')
        soma = soma + notas[i]

    print(f'Média: {(soma/x):.2f}')

else:
    print('Número de notas inválido.')