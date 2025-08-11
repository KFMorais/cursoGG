'''
from time import sleep
from random import randint
n_sorteados = []
n_descartados = []

while True:
    escolhido = randint(0,10)
    
    if escolhido in n_sorteados:
        n_descartados.append(escolhido)
    else:
        print(f'O número sorteado foi: {escolhido}')
        n_sorteados.append(escolhido)
    if len(n_sorteados) == 11:
        break
    sleep(1)
    
print('FIM!!!')
    print('==============================')
    print(f'O número escolhido foi: {escolhido}')
    print(f'Lista de números sorteados {n_sorteados}')
    print(f'Lista de números descartados {n_descartados}')

'''
from os import system
from random import choice
from time import sleep
system('cls')
numeros = []
n_sorteados = []
x = 0
while x <= 79:
    x += 1
    numeros.append(x)

print(f'Em instantes iniciaremos o Bingo da Família Farias!!!')
sleep(10)
system('cls')

input('Tecle "Enter" para iniciar!!!')
system('cls')
ciclos = 0
menu = 1
while menu != 0:
    sorteados = choice(numeros)
    print('''
          
''')    
    print(f'\033[32mO {ciclos+1}º número sorteado foi: {sorteados}\033[m')
    print('''
          
''')
    numeros.remove(sorteados)
    n_sorteados.append(sorteados)
    print(f'\033[33mNúmeros sorteados até o momento: {n_sorteados}\033[m')
    print('''
          
''')    
    menu = int(input('Aperte "1" para sortear o próximo número, "0" para encerrar o jogo ou 99 para ver os itens sorteados organizados de forma crescente: '))    
    system('cls')
    if menu == 99:
        print(f'\033[32mO {ciclos+1}º (último) número sorteado foi: {sorteados}\033[m')
        print('''
          
''')
        print(sorted(n_sorteados))
          
        menu = int(input('Aperte "1" para sortear o próximo número e "0" para encerrar o jogo: '))    
    system('cls')
    ciclos +=1
    
print(f'Foram sorteadas {ciclos} pedras')
print(n_sorteados)




