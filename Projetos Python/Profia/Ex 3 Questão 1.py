jogador = list()
pontuacao = list()
contador = 0
soma = 0

while True:
        entrada = (input('digite o nome do Jogador: ')).title()
        if (entrada == "Sair") and (contador == 0):
                print('Nenhum jogador foi registrado')
                break
        if (entrada == "Sair"):
                break
        else:
                jogador.append(entrada)
                entrada2 = int(input('digite a pontuacao do acleta: '))
                pontuacao.append(entrada2)
                soma = soma + entrada2
        contador = contador + 1

if (contador != 0):
        mm = pontuacao[0]
        posicao = 0

        for i, e in enumerate(pontuacao):
                if (e < mm):
                        mm = e
                        posicao = i
        
        print (jogador[posicao]) #Jogador que fez a menor quantidade de pontos   

        mm = pontuacao[0]
        posicao = 0

        for j, f in enumerate(pontuacao):
                if (f > mm):
                        mm = f
                        posicao = j
        
        print (jogador[posicao]) #Jogador que fez a maior quantidade de pontos

        print(f'{(soma/contador):.2f}')