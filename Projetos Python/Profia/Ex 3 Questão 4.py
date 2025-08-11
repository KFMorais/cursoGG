#Atribuições

from math import ceil
preco_c = 7.89 #preço por caixa
caixa = 12 #quantidade de pregos por caixa
q_pregos = 0
soma = 0

#Entrada

while(True):
    q_pregos = int(input ("informe a quantidade de pregos necessários: "))
    if (q_pregos % 2 == 1):
        break
    soma = soma + q_pregos #total de pregos necessários

n_caixas = ceil(soma/12)

#Saida

preco_final = (n_caixas * preco_c)




#Dica from time import sleep
#Dica sleep(tempo em segundos)